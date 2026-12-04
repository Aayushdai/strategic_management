"""Sales page data: quotations, confirmed sales orders, invoicing and customer deliveries for a period and branch.
Part of strategic.performance.dashboard. Figures use the same rules as the Sales goals (services/kpi_sources/sales.py).
The POS & Finance page is unchanged; its sales total already includes posted invoices of these orders."""

from collections import defaultdict

from odoo import api, fields, models
from odoo.exceptions import AccessError

from ..services.kpi_sources.sales import amount_to_invoice, order_amount, quotation_outcomes, sales_orders

_TOP = 5
_ATTENTION_LIMIT = 10


class StrategicPerformanceDashboardSalesOrders(models.AbstractModel):
    _inherit = "strategic.performance.dashboard"

    @api.model
    def get_sales_orders_data(self, date_start=False, date_end=False, warehouse_id=False):
        """Return Sales page figures for Head Office (any branch), Branch Managers and Sales department Employees (their own branch)."""
        role = self._strategic_role()  # Admin stops here.
        if role == "employee":
            branch, departments, error = self._employee_access()  # re-read from the account, never from the request
            if error or "sales_orders" not in departments.mapped("code"):
                raise AccessError(error or "You are not assigned to the Sales department.")
            permitted = selected = branch
        elif role in ("head_office", "branch_manager"):
            permitted, selected = self._strategic_branch_scope(role, warehouse_id)
        else:
            raise AccessError("The Sales page is for Head Office, Branch Managers and the Sales department.")
        start, end = self._resolve_period(date_start, date_end)
        warehouses = selected or permitted
        company, env = self.env.company, self.env
        currency = company.currency_id
        result = {
            "available": "sale.order" in env.registry.models,
            "period": {"start": fields.Date.to_string(start), "end": fields.Date.to_string(end)},
            "currency": {"symbol": currency.symbol or "", "position": currency.position or "before",
                         "decimal_places": currency.decimal_places if currency else 2},
            "branch_options": [{"id": w.id, "name": w.display_name} for w in permitted],
            "selected_warehouse_id": selected.id if selected else False,
            "messages": [],
        }
        if not result["available"]:
            result["messages"].append("The Sales app is not installed.")
            return result
        start_utc, end_utc = self._overview_utc_bounds(start, end)
        problems = []

        def amount(order, value=None):
            converted, problem = order_amount(env, company, order, value)
            if problem:
                problems.append(problem)
            return converted or 0.0

        confirmed = sales_orders(env, company, warehouses, start_utc, end_utc, states=["sale"])
        won, lost, still_open = quotation_outcomes(env, company, warehouses, start_utc, end_utc)
        invoice_orders, invoice_total, invoice_problems = amount_to_invoice(env, company, warehouses, end_utc)
        problems += invoice_problems
        # Late: goods still to ship after the day they were promised (or expected) has ended, in the company's time zone.
        # By day, not by the minute: with no lead time Odoo's expected date is the confirmation moment itself.
        today = fields.Date.context_today(self)
        due_day = lambda o: fields.Datetime.context_timestamp(self, o.commitment_date or o.expected_date).date()
        late = sales_orders(env, company, warehouses, states=["sale"]).filtered(
            lambda o: o.picking_ids and o.delivery_status != "full" and (o.commitment_date or o.expected_date) and due_day(o) < today)

        confirmed_amounts = {order.id: amount(order) for order in confirmed}
        customers, people = defaultdict(lambda: [0.0, 0]), defaultdict(lambda: [0.0, 0])
        for order in confirmed:
            for bucket, key in ((customers, order.partner_id.commercial_partner_id.display_name or "No customer"),
                                (people, order.user_id.name or "No salesperson")):
                bucket[key][0] += confirmed_amounts[order.id]
                bucket[key][1] += 1

        def top(bucket):
            rows = sorted(bucket.items(), key=lambda item: -item[1][0])[:_TOP]
            return [{"name": name, "amount": round(value, 2), "orders": count} for name, (value, count) in rows]

        attention = [{
            "id": order.id, "name": order.name, "customer": order.partner_id.display_name or "",
            "branch": order.warehouse_id.display_name or "", "amount": round(amount(order), 2),
            "reason": "Delivery late since %s" % fields.Date.to_string(due_day(order)),
            "date": fields.Date.to_string(due_day(order)),
        } for order in late]
        attention += [{
            "id": order.id, "name": order.name, "customer": order.partner_id.display_name or "",
            "branch": order.warehouse_id.display_name or "",
            "amount": round(amount(order, sum(order.order_line.mapped("untaxed_amount_to_invoice"))), 2),
            "reason": "Still to invoice", "date": fields.Date.to_string(order.date_order.date()),
        } for order in invoice_orders - late]
        attention.sort(key=lambda row: row["date"])

        decided = len(won) + len(lost)
        result.update({
            "confirmed_count": len(confirmed),
            "confirmed_amount": round(sum(confirmed_amounts.values()), 2),
            "open_quote_count": len(still_open),
            "open_quote_amount": round(sum(amount(order) for order in still_open), 2),
            "win_rate": round(len(won) * 100.0 / decided, 1) if decided else False,
            "won_count": len(won), "lost_count": len(lost),
            "to_invoice_amount": round(invoice_total, 2), "to_invoice_count": len(invoice_orders),
            "late_count": len(late),
            "top_customers": top(customers),
            "salespeople": top(people),
            "attention": attention[:_ATTENTION_LIMIT],
            "attention_total": len(attention),
            # Odoo's own lists of the orders behind each figure; offered to Head Office only (see _overview_drill).
            "drill": {
                "confirmed": self._overview_drill("sale.order", None, "Confirmed sales orders", ids=confirmed.ids),
                "open": self._overview_drill("sale.order", None, "Open quotations", ids=still_open.ids),
                "to_invoice": self._overview_drill("sale.order", None, "Orders to invoice", ids=invoice_orders.ids),
                "late": self._overview_drill("sale.order", None, "Late deliveries", ids=late.ids),
            },
        })
        if problems:
            result["messages"].append("Some orders are left out of the totals: %s." % "; ".join(sorted(set(problems))[:5]))
        if not confirmed and not still_open and not won and not lost and selected:
            result["messages"].append("No sales orders use this branch's warehouse in the period. Set the warehouse on each sales order.")
        return result
