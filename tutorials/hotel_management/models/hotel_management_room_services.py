from odoo import fields, models

class HotelManagementRoomServices(models.Model):
    _name = 'hotel.management.room.services'
    _description = 'Hotel Management Room Services'

    name = fields.Char(string='Service Name', required=True)
    room_id = fields.Many2one('hotel.management.rooms', string='Rooms')
    status = fields.Selection([
        ('requested', 'Requested'),
        ('in_progress', 'In Progress'),
        ('done', 'Done'),
    ],
        default='requested',
        string='Status'
    )

    company_id = fields.Many2one('res.company', 'Company', ondelete='cascade', default=lambda self: self.env.company)

    def action_change_to_in_progress(self):
        self.status = 'in_progress'

    def action_change_to_done(self):
        self.status = 'done'