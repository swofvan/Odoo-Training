from odoo import fields, models

class HotelManagementHotelFacilities(models.Model):
    _name = 'hotel.management.hotel.facilities'
    _description = 'Hotel Management Hotel Facilities'

    name = fields.Char('Name',required=True)
    price = fields.Float('Price')

    payment_ids = fields.One2many('hotel.management.payment', 'hotel_facility_id', ondelete='cascade')
    company_id = fields.Many2one('res.company', 'Company', ondelete='cascade', default=lambda self: self.env.company)