"""Café measures: food cost %, sales per staff hour and products that ran out, on real POS, attendance and stock records."""

from odoo.addons.strategic_management.models.goal_setup import MEASURES
from odoo.addons.strategic_management.models.goal_templates import TEMPLATE_BY_KEY
from odoo.addons.strategic_management.services.kpi_sources import collect_inventory_result, collect_pos_result
from odoo.tests.common import TransactionCase, tagged

START, END = "2001-02-01", "2001-02-28"


@tagged("post_install", "-at_install")
class TestCafeMeasures(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.branch = cls.env["stock.warehouse"].create({"name": "CM Branch 1", "code": "CMB1", "company_id": cls.company.id})
        cls.branch2 = cls.env["stock.warehouse"].create({"name": "CM Branch 2", "code": "CMB2", "company_id": cls.company.id})
        cls.pos = cls.env["pos.config"].create({"name": "CM POS", "picking_type_id": cls.branch.pos_type_id.id})
        cls.latte = cls.env["product.product"].create({"name": "CM Latte", "available_in_pos": True, "list_price": 100.0})
        cls.currency = cls.company.currency_id.name

    def _order(self, amount, cost, computed=True, day="2001-02-10"):
        session = self.env["pos.session"].search([("config_id", "=", self.pos.id), ("state", "!=", "closed")], limit=1) \
            or self.env["pos.session"].create({"config_id": self.pos.id, "user_id": self.env.uid})
        return self.env["pos.order"].create({
            "session_id": session.id, "company_id": self.company.id, "state": "paid", "date_order": "%s 06:00:00" % day,
            "amount_tax": 0.0, "amount_total": amount, "amount_paid": amount, "amount_return": 0.0,
            "lines": [(0, 0, {"product_id": self.latte.id, "qty": 1, "price_unit": amount, "price_subtotal": amount,
                              "price_subtotal_incl": amount, "full_product_name": "CM Latte", "total_cost": cost,
                              "is_total_cost_computed": computed})]})

    def _collect(self, calculation, unit, branch=None, source="pos"):
        Kpi = self.env["strategic.kpi.definition"]
        kpi = Kpi.search([("code", "=", "CM-%s" % calculation), ("company_id", "=", self.company.id)]) or Kpi.create({
            "name": calculation, "code": "CM-%s" % calculation, "company_id": self.company.id, "unit": unit, "direction": "higher",
            "source_type": source, "calculation_type": calculation})
        target = self.env["strategic.kpi.target"].create({
            "kpi_id": kpi.id, "date_start": START, "date_end": END, "scope": "branch" if branch else "organization",
            "warehouse_id": branch.id if branch else False, "target_value": 1.0, "state": "approved"})
        version = kpi._get_definition_version_for_period(START, END)
        return (collect_pos_result if source == "pos" else collect_inventory_result)(target, version)

    # ------------------------------------------------------------------ food cost %
    def test_food_cost_is_cost_of_items_sold_over_net_sales(self):
        self._order(100.0, 30.0)
        self._order(300.0, 90.0)
        result = self._collect("pos_food_cost_pct", "%")
        self.assertEqual(result["status"], "valid", result["reason"])
        self.assertAlmostEqual(result["value"], 30.0)

    def test_food_cost_refuses_items_without_cost_or_open_sessions(self):
        self._order(100.0, 0.0)
        self.assertEqual(self._collect("pos_food_cost_pct", "%")["status"], "data_quality_issue", "a cost of 0 would understate it")
        self._order(100.0, 30.0, computed=False)
        self.assertEqual(self._collect("pos_food_cost_pct", "%")["status"], "not_evaluated", "session still open")

    # ------------------------------------------------------------------ sales per staff hour
    def _staff(self, login, branch):
        user = self.env["res.users"].with_context(no_reset_password=True).create({
            "name": login, "login": login, "company_id": self.company.id, "company_ids": [(6, 0, self.company.ids)],
            "strategic_branch_warehouse_id": branch.id})
        return self.env["hr.employee"].create({"name": login, "user_id": user.id, "company_id": self.company.id})

    def test_sales_per_staff_hour_uses_the_branchs_checked_in_hours(self):
        self._order(400.0, 100.0)
        here, elsewhere = self._staff("cm_barista", self.branch), self._staff("cm_other", self.branch2)
        Attendance = self.env["hr.attendance"]
        Attendance.create({"employee_id": here.id, "check_in": "2001-02-10 02:00:00", "check_out": "2001-02-10 06:00:00"})
        Attendance.create({"employee_id": elsewhere.id, "check_in": "2001-02-10 02:00:00", "check_out": "2001-02-10 10:00:00"})
        result = self._collect("pos_sales_per_staff_hour", self.currency, self.branch)
        self.assertEqual(result["status"], "valid", result["reason"])
        self.assertAlmostEqual(result["value"], 100.0, msg="400 sales / 4 hours; the other branch's shift is not counted")
        Attendance.create({"employee_id": here.id, "check_in": "2001-02-11 02:00:00"})
        self.assertEqual(self._collect("pos_sales_per_staff_hour", self.currency, self.branch)["status"], "not_evaluated",
                         "an open shift makes the hours incomplete")

    # ------------------------------------------------------------------ products that ran out
    def _move(self, product, quantity, day, incoming=True):
        stock, outside = self.branch.lot_stock_id, self.env.ref("stock.stock_location_suppliers" if incoming else "stock.stock_location_customers")
        source, destination = (outside, stock) if incoming else (stock, outside)
        move = self.env["stock.move"].create({"product_id": product.id, "product_uom_qty": quantity, "uom_id": product.uom_id.id,
                                              "location_id": source.id, "location_dest_id": destination.id, "company_id": self.company.id})
        move._action_confirm()
        move.quantity = quantity
        move.picked = True
        move._action_done()
        move.write({"date": "%s 06:00:00" % day})
        move.move_line_ids.write({"date": "%s 06:00:00" % day})

    def test_products_that_ran_out_are_counted_from_stock_history(self):
        self.assertEqual(self._collect("inventory_stock_out_products", "products", self.branch, "inventory")["status"], "not_evaluated",
                         "no minimum stock rule: nothing is judged")
        milk, beans, cups = (self.env["product.product"].create({"name": name, "is_storable": True}) for name in ("CM Milk", "CM Beans", "CM Cups"))
        for product in (milk, beans):
            self.env["stock.warehouse.orderpoint"].create({"product_id": product.id, "warehouse_id": self.branch.id,
                                                           "location_id": self.branch.lot_stock_id.id, "product_min_qty": 2.0, "product_max_qty": 10.0})
        self._move(milk, 10.0, "2001-01-20")  # opening stock
        self._move(milk, 10.0, "2001-02-05", incoming=False)  # empty for a while: ran out
        self._move(milk, 5.0, "2001-02-08")
        self._move(beans, 10.0, "2001-01-20")
        self._move(beans, 3.0, "2001-02-05", incoming=False)
        self._move(cups, 1.0, "2001-01-20")
        self._move(cups, 1.0, "2001-02-05", incoming=False)  # ran out, but cups have no rule
        result = self._collect("inventory_stock_out_products", "products", self.branch, "inventory")
        self.assertEqual(result["status"], "valid", result["reason"])
        self.assertEqual(result["value"], 1.0)
        self.assertIn("CM Milk", result["reason"])
        self.assertEqual(self._collect("inventory_stock_out_products", "products", self.branch2, "inventory")["status"], "not_evaluated")

    # ------------------------------------------------------------------ Business Goals options
    def test_goal_options_are_registered_in_their_areas(self):
        for key, area in (("food_cost", "sales_finance"), ("sales_per_staff_hour", "people"), ("stock_outs", "operations")):
            template = TEMPLATE_BY_KEY[key]
            self.assertEqual((template["area"], MEASURES[template["measure"]]["area"], template["status"]), (area, area, "available"))
