"""Sales app (quotations and sales orders) source adapter, shared with the Sales page.

Rules used by both: an order belongs to the branch of its warehouse; confirmed = state "sale", dated by date_order
(Odoo sets it to the confirmation time); a quotation is won when confirmed and lost when cancelled or past its
expiration date while still open; amounts exclude tax and are converted to company currency at the order date.
"""

from odoo import fields

from .common import DATA_QUALITY, NOT_EVALUATED, VALID, reporting_period_utc, source_result, validate_scope
from .purchase import scope_warehouses, to_company_amount

SALES_CALCULATIONS = {"sales_confirmed_amount", "sales_quotation_win_pct", "sales_amount_to_invoice"}
OPEN_QUOTE_STATES = ["draft", "sent"]


def sales_orders(env, company, warehouses, start_utc=None, end_utc=None, states=None):
    """Orders of the company's branches dated in [start, end); either bound may be left open."""
    domain = [("company_id", "=", company.id), ("warehouse_id", "in", warehouses.ids)]
    if states:
        domain.append(("state", "in", states))
    if start_utc:
        domain.append(("date_order", ">=", fields.Datetime.to_string(start_utc)))
    if end_utc:
        domain.append(("date_order", "<", fields.Datetime.to_string(end_utc)))
    return env["sale.order"].sudo().search(domain, order="date_order, id")


def order_amount(env, company, order, amount=None):
    """(amount excluding tax in company currency, problem); never a silent 1:1 conversion."""
    return to_company_amount(env, company, order.amount_untaxed if amount is None else amount, order.currency_id,
                             order.date_order, order.name)


def quotation_outcomes(env, company, warehouses, start_utc, end_utc):
    """(won, lost, still_open) orders among the quotations dated in the period."""
    orders = sales_orders(env, company, warehouses, start_utc, end_utc)
    today = fields.Date.context_today(env["sale.order"])
    expired = orders.filtered(lambda o: o.state in OPEN_QUOTE_STATES and o.validity_date and o.validity_date < today)
    won = orders.filtered(lambda o: o.state == "sale")
    lost = orders.filtered(lambda o: o.state == "cancel") | expired
    return won, lost, orders.filtered(lambda o: o.state in OPEN_QUOTE_STATES) - expired


def amount_to_invoice(env, company, warehouses, before_utc):
    """Confirmed orders up to ``before_utc`` with something left to invoice: (orders, total, problems).

    Uses Odoo's own "untaxed amount to invoice" per line, so it follows each product's invoicing policy
    (ordered or delivered quantities). It is the state now; past states are not kept by Odoo.
    """
    total, problems, rows = 0.0, [], env["sale.order"].browse()
    for order in sales_orders(env, company, warehouses, end_utc=before_utc, states=["sale"]):
        amount, problem = order_amount(env, company, order, sum(order.order_line.mapped("untaxed_amount_to_invoice")))
        if problem:
            problems.append(problem)
        elif amount > 0.005:
            total += amount
            rows |= order
    return rows, total, problems


def collect_sales_result(target, version):
    env = target.env
    empty = env["sale.order"].browse()
    calc = version.calculation_type
    issue = validate_scope(target)
    start_utc = end_utc = None
    if not issue:
        start_utc, end_utc, issue = reporting_period_utc(target)
    if not issue and calc not in SALES_CALCULATIONS:
        issue = "This measure is not read from the Sales app."
    if issue:
        return source_result(target, version, DATA_QUALITY, None, issue, "sale.order", empty)
    company, warehouses = target.company_id, scope_warehouses(target)

    if calc == "sales_amount_to_invoice":
        orders, total, problems = amount_to_invoice(env, company, warehouses, end_utc)
        if problems:
            return source_result(target, version, DATA_QUALITY, None,
                                 "The amount to invoice cannot be measured reliably: %s." % "; ".join(problems[:10]), "sale.order", orders)
        return source_result(target, version, VALID, total,
                             "%s confirmed orders still to invoice (excluding tax), confirmed before the end of the period." % len(orders),
                             "sale.order", orders)

    if calc == "sales_quotation_win_pct":
        won, lost, still_open = quotation_outcomes(env, company, warehouses, start_utc, end_utc)
        if not won and not lost:
            return source_result(target, version, NOT_EVALUATED, None,
                                 "No quotation of this period has been confirmed, cancelled or expired yet.", "sale.order", still_open)
        return source_result(target, version, VALID, len(won) * 100.0 / (len(won) + len(lost)),
                             "%s won, %s lost (cancelled or expired); %s still open and not counted." % (len(won), len(lost), len(still_open)),
                             "sale.order", won | lost)

    orders = sales_orders(env, company, warehouses, start_utc, end_utc, states=["sale"])
    total, problems = 0.0, []
    for order in orders:
        amount, problem = order_amount(env, company, order)
        if problem:
            problems.append(problem)
        else:
            total += amount
    if problems:
        return source_result(target, version, DATA_QUALITY, None,
                             "Confirmed sales cannot be added up reliably: %s." % "; ".join(problems[:10]), "sale.order", orders)
    # The query worked and found nothing: no confirmed sales is a real zero, not missing data.
    return source_result(target, version, VALID, total,
                         "%s sales orders confirmed in the period, excluding tax." % len(orders), "sale.order", orders)
