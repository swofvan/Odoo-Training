from odoo import fields, models, api

class HotelManagementRoom(models.Model):
    _name = 'hotel.management.rooms'
    _description = 'hotel Management Room'
    _rec_name = 'room_no'

    room_no = fields.Integer('Room No',required=True)
    bed_type = fields.Selection([
        ('single', 'Single'),
        ('double', 'Double'),
        ('dormitory', 'Dormitory')
    ],
        string='Bed Type',
    )

    room_image = fields.Image('Room Image')

    available_beds = fields.Integer('Available Beds', required=True)
    rate = fields.Float('Rate',required=True)
    facility_ids = fields.Many2many('hotel.management.rooms.facilities', string='Facilities')
    state = fields.Selection([
        ('available', 'Available'),
        ('not_available', 'Not Available'),
    ],
        string='State', default='available'
    )

    accommodation_ids = fields.One2many('hotel.management.accommodation','room_id', store=True)
    room_service_ids = fields.One2many('hotel.management.room.services','room_id')
    company_id = fields.Many2one('res.company', 'Company', ondelete='cascade', default=lambda self: self.env.company)

    check_in_date_time = fields.Datetime('Check In Date', related='accommodation_ids.check_in_date_time')
    check_out_date_time = fields.Datetime('Check In Date', related='accommodation_ids.check_out_date_time')