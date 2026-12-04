"""The old "Sales" department always meant Point of Sale; the new "Sales" department is the Sales app (quotations and orders).
Department data is noupdate, so the rename is applied here."""

from odoo import SUPERUSER_ID, api


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    department = env.ref("strategic_management.department_sales", raise_if_not_found=False)
    if department and department.name == "Sales":
        department.name = "POS"
