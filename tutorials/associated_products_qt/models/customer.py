from odoo import models, fields

class Customer(models.Model):
    _inherit = 'res.partner'

    product_ids = fields.Many2many('product.product', string='Associated Products')
