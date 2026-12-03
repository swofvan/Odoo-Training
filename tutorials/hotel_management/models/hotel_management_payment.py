from odoo import fields, models


class HotelManagementPayment(models.Model):
    _name = 'hotel.management.payment'
    _description = 'Hotel Management Payment'



    name = fields.Char(string='Name')
    description = fields.Char(string='Description')
    units = fields.Char(string='Units')
    quantity = fields.Integer(string='Quantity')
    unit_price = fields.Float(string='Unit Price')
    subtotal = fields.Float(string='Subtotal')

    accommodation_id = fields.Many2one('hotel.management.accommodation', string='Accommodation', ondelete="cascade")
    order_id = fields.Many2one('hotel.management.food.order', string=' Food Order', ondelete="cascade")
    hotel_facility_id = fields.Many2one('hotel.management.hotel.facilities', string='Hotel Facilities', ondelete="cascade", unique=True)

    company_id = fields.Many2one('res.company', 'Company', ondelete='cascade', default=lambda self: self.env.company)
