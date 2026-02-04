from odoo import models, fields


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    vendor_ids = fields.Many2many(
        comodel_name="res.partner",
        string="Vendors",
        domain=[("supplier_rank", ">", 0)],
        help="Assign this RFQ to multiple vendors.",
    )
