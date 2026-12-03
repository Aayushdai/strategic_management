"""Refresh approved purchase-quantity KPI snapshots on PO confirmation."""

import logging

from odoo import api, fields, models
from odoo.exceptions import UserError

from ..services.kpi_sources.common import reporting_period_utc
from ..services.kpi_sources.purchase import collect_purchase_result


_logger = logging.getLogger(__name__)


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    @api.model
    def default_get(self, fields_list):
        values = super().default_get(fields_list)
        if "picking_type_id" not in fields_list:
            return values

        user = self.env.user
        # Employees and Branch Managers (which implies Employee) may only order for their own branch.
        if not user.has_group("strategic_management.group_strategic_employee") \
                or user.has_group("strategic_management.group_strategic_head_office_manager"):
            return values

        warehouse = user._strategic_access_branch()
        if not warehouse or warehouse.company_id != self.env.company:
            return values

        picking_type = self.env["stock.picking.type"].browse(values.get("picking_type_id")).exists()
        if not picking_type or picking_type.warehouse_id != warehouse:
            values["picking_type_id"] = warehouse.in_type_id.id
        return values

    def _strategic_confirm_refused(self):
        """An Employee prepares RFQs; only a Branch Manager or Head Office confirms them."""
        user = self.env.user
        return not self.env.su and user.has_group("strategic_management.group_strategic_employee") \
            and not user.has_group("strategic_management.group_strategic_branch_manager")

    def button_confirm(self):
        if self._strategic_confirm_refused():
            raise UserError("Only a Branch Manager or Head Office can confirm a purchase order.")
        return super().button_confirm()

    def _approval_allowed(self):
        # Also closes calling button_approve directly, which skips button_confirm.
        return not self._strategic_confirm_refused() and super()._approval_allowed()

    def button_approve(self, force=False):
        """Refresh relevant ordered-quantity KPIs once a PO becomes confirmed."""
        result = super().button_approve(force=force)
        confirmed_orders = self.filtered(
            lambda order: order.state in ("purchase", "done") and order.date_approve
        )
        confirmed_orders._refresh_strategic_purchase_ordered_kpis()
        return result

    def _refresh_strategic_purchase_ordered_kpis(self):
        """Create fresh snapshots only for approved targets covering this PO's period.

        This is an internal event hook, not a user-facing evaluation action. The
        existing collector continues to enforce source, branch and UoM contracts;
        evaluation records remain immutable and source-key idempotency is retained.
        A KPI-side failure is logged and must not roll back the business operation
        of confirming a purchase order.
        """
        Target = self.env["strategic.kpi.target"].sudo()
        Evaluation = self.env["strategic.kpi.evaluation"].sudo()

        for order in self:
            approval_time = fields.Datetime.to_datetime(order.date_approve) if order.date_approve else False
            if not approval_time or not order.company_id:
                continue
            ordered_product_ids = set(order.order_line.mapped("product_id").ids)
            if not ordered_product_ids:
                continue

            targets = Target.with_company(order.company_id).search([
                ("company_id", "=", order.company_id.id),
                ("state", "=", "approved"),
                ("scope", "in", ["organization", "branch"]),
            ])

            for target in targets:
                try:
                    # An order routed to Branch A must not refresh Branch B's
                    # target. Organization-level targets intentionally aggregate
                    # confirmed orders across the company.
                    if target.scope == "branch":
                        order_warehouse = order.picking_type_id.warehouse_id
                        if not order_warehouse or target.warehouse_id != order_warehouse:
                            continue

                    version = target.kpi_id._get_definition_version_for_period(
                        target.date_start, target.date_end
                    )
                    if (
                        version.source_type != "purchase"
                        or version.calculation_type != "purchase_ordered_quantity"
                        or not version.source_product_id
                        or version.source_product_id.id not in ordered_product_ids
                    ):
                        continue

                    period_start, period_end, issue = reporting_period_utc(target)
                    if issue:
                        _logger.warning(
                            "Skipping automatic purchase KPI refresh for target %s: %s",
                            target.display_name,
                            issue,
                        )
                        continue
                    if not (period_start <= approval_time < period_end):
                        continue

                    # Isolate each target so a single malformed KPI definition
                    # cannot prevent confirmation or refresh of other targets.
                    with self.env.cr.savepoint():
                        result = collect_purchase_result(target, version)
                        Evaluation.with_company(order.company_id)._create_from_source_adapter(
                            target, version, result
                        )
                except Exception:
                    _logger.exception(
                        "Automatic ordered-quantity KPI refresh failed for target %s "
                        "after confirming Purchase Order %s",
                        target.display_name,
                        order.name,
                    )
