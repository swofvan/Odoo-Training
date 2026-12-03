from odoo import api, fields, models
from odoo.fields import Command


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    associated_product = fields.Boolean(string="Add Associated Product")

    @api.onchange('associated_product')
    def onchange_associated_product(self):
        """
        checking associated_product is true or false,
        if true fetching product from associated_product of current partner,
        then creating a sale order line.
        if false, removing the product from order line,
        """

        if self.associated_product:
            for product in self.partner_id.product_ids:
                self.update({
                    'order_line': [Command.create({
                        'product_id': product.id,
                        'order_id': self._origin.id,
                        'product_uom_qty': 1
                    }),]
                })
        else:
            for product in self.partner_id.product_ids:
                order_lines = self.mapped(lambda line: line.order_line.filtered(lambda i: i.product_id.id == product.id))

                for line in order_lines:

                    self.update({
                        'order_line': [Command.delete(line.id)],
                    })