from odoo import models, fields

class HotelManagementOrderLineWizard(models.TransientModel):
    _name = 'hotel.management.order.line.wizard'
    _description = 'Order Line Wizard'

    quantity = fields.Integer('Quantity')
    food_item_id = fields.Many2one('hotel.management.food.items', default=lambda self: self.env.context.get('active_id'), required=True)
    food_image = fields.Image('Food Image', related= 'food_item_id.image')
    food_name = fields.Char('Food Image', related= 'food_item_id.name')

    def action_add_to_food_order_line(self):
        """
        creating a new record for order line
        """
        record = self.env['hotel.management.food.order.lines'].create({
            'food_item_id': self.env.context.get('food_item_id'),
            'quantity': self.quantity,
            'order_id': self.env.context.get('default_order_id'),
            'line_total': self.env.context.get('line_total'),
        })

        return record
