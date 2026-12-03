from odoo import fields, models

class HotelManagementRoomsFacilities(models.Model):
    _name = 'hotel.management.rooms.facilities'
    _description = 'Hotel Management Rooms Facilities'

    name = fields.Char(string="Name", required=True)
    company_id = fields.Many2one('res.company', 'Company', ondelete='cascade', default=lambda self: self.env.company)