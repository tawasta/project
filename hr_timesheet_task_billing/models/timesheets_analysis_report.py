from odoo import api, fields, models


class TimesheetsAnalysisReport(models.Model):
    _inherit = "timesheets.analysis.report"

    # Report search views are built from the timesheet search view, so its billing
    # filters need this field on the report model as well.
    billing_enabled = fields.Boolean(
        string="Billing",
        readonly=True,
        help="Billable flag copied from the related task.",
    )

    @api.model
    def _select(self):
        return (
            super()._select()
            + """,
            A.billing_enabled AS billing_enabled
        """
        )
