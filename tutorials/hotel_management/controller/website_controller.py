from odoo import http
from odoo.http import request
from odoo.fields import Command

class WebsiteRoomBookingForm(http.Controller):

    """
    Fetch data from website room booking form and creating a new Accommodation record
    """

    @http.route('/website/accommodation/create', type='jsonrpc', auth="public",  csrf=True)
    def create_room_booking(self, **post,):
        """
        Fetch data from website room booking form and creating a new Accommodation record
        """

        date_str = str(post.get('check_in'))
        date_replace = date_str.replace('T', ' ')

        request.env['hotel.management.accommodation'].sudo().create({
            'guest_id': request.env.user.partner_id.id,
            'bed_type': post.get('bed_type'),
            'check_in_date_time': date_replace,
            'expected_length_of_stay': post.get('expected_days'),
            'facility_ids' : [
                Command.link(int(facility)) for facility in post.get('room_facilities')
            ],
            'room_id': post.get('room_no'),
        })

        return True

    @http.route(['/website/booking/success'], type='http', auth="public", website=True)
    def room_booking_success(self, **kw):
        return request.render('hotel_management.booking_success_template')
