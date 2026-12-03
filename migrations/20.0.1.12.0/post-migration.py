"""Apply native app groups to employees who already have department assignments."""

from odoo import SUPERUSER_ID, api


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    env["res.users"].search([("strategic_department_ids", "!=", False)])._sync_department_app_groups()
