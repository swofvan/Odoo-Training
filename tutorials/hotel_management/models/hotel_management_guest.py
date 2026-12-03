from odoo import fields, models

class HotelManagementGuest(models.Model):
    _name = 'hotel.management.guest'
    _description = 'Hotel Management Guest'
    _rec_name = 'guest_id'

    guest_id = fields.Many2one('res.partner', string='Guest')
    age = fields.Integer(string='Age')
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other')
    ], string='Gender')

    additional_guest_id = fields.Many2one('hotel.management.accommodation', string='Additional guest')
