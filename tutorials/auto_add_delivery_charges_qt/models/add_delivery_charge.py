from odoo import models

class AddDeliveryCharges(models.Model):
    _inherit = "sale.order"

    def _add_delivery_charge(self):
        if self.amount_untaxed < 1500:

            order_lines = self.order_line.create({
                'name': 'Delivery charge',
                'product_id': self.env.ref('auto_add_delivery_charges_qt.delivery_product_demo').id,
                'order_id': self.id,
            })

            return order_lines

    def action_confirm(self):
        res = super().action_confirm()
        self._add_delivery_charge()
        return res

    # def action_confirm(self):
    #     res = super().action_confirm()
    #     self._add_partnership()
    #     return res

    # def _add_partnership(self):
    #     for so in self:
    #         if not so.assigned_grade_id:
    #             continue
    #         so.partner_id.commercial_partner_id.grade_id = so.assigned_grade_id