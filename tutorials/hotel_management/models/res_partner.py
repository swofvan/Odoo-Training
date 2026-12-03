from odoo import fields, models

class ResPartner(models.Model):
    _inherit = "res.partner"

    is_hotel_guest = fields.Boolean(string="Is Hotel Guest")
    accommodation_id = fields.Many2one( 'hotel.management.accommodation', string="Accommodation Id")