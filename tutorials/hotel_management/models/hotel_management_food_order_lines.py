from soupsieve.css_types import Null

from odoo import fields, models, api

class HotelManagementFoodOrderLines(models.Model):
    _name = 'hotel.management.food.order.lines'
    _description = 'Hotel Management Food Order Lines'

    food_item_id = fields.Many2one("hotel.management.food.items", "Food Item")
    quantity = fields.Integer('Quantity')
    order_id = fields.Many2one('hotel.management.food.order', 'Order', ondelete="cascade")

    line_total = fields.Float('Total Amount', compute='_compute_line_total', store=True,)

    company_id = fields.Many2one('res.company', 'Company', ondelete='cascade', default=lambda self: self.env.company)


    @api.depends('food_item_id')
    def _compute_line_total(self):

        """
        computing the total amount of a food item
        """
        for record in self:
            if record.food_item_id:
                record.line_total = record.food_item_id.price * record.quantity