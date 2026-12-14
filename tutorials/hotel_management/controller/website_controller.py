# from odoo import http
# from odoo.http import request
#
# class WebsiteRoomBookingForm(http.Controller):
#
#     @http.route(['/website/booking/form'], type='http', auth="public", website=True)
#     def room_booking_form(self, **kw):
#         return request.render('hotel_management.room_booking_form_template')
#
#     @http.route(['/website/accommodation/create'], type='http', auth="public", methods=['POST'], website=True, csrf=True)
#     def create_room_booking(self, **post):
#
#         date_str = str(post.get('check_in_date_time'))
#         date_replace = date_str.replace('T', ' ')
#
#         request.env['hotel.management.accommodation'].sudo().create({
#             'guest_id': request.env.user.partner_id.id,
#             'bed_type': post.get('bed_type'),
#             'check_in_date_time': date_replace,
#             'expected_length_of_stay': post.get('expected_length_of_stay'),
#         })
#         return request.render('hotel_management.booking_success_template')
#

from odoo import http
from odoo.http import request

class WebsiteRoomBookingForm(http.Controller):

    @http.route(['/website/booking/form'], type='http', auth="public", website=True)
    def room_booking_form(self, **kw):
        return request.render('hotel_management.room_booking_form_template')

    @http.route('/website/accommodation/create', type='jsonrpc', auth="public",  csrf=True)
    def create_room_booking(self, **post,):

        date_str = str(post.get('check_in'))
        date_replace = date_str.replace('T', ' ')

        request.env['hotel.management.accommodation'].sudo().create({
            'guest_id': request.env.user.partner_id.id,
            'bed_type': post.get('bed_type'),
            'check_in_date_time': date_replace,
            'expected_length_of_stay': post.get('expected_days'),
        })
        # return request.render('hotel_management.booking_success_template')
        return True






    # @http.route(['/website/accommodation/create'], type='jsonrpc', auth="public", methods=['POST'], website=True, csrf=True)
    # def create_room_booking(self, **post):
    #
    #     date_str = str(post.get('check_in_date_time'))
    #     date_replace = date_str.replace('T', ' ')
    #
    #     request.env['hotel.management.accommodation'].sudo().create({
    #         'guest_id': request.env.user.partner_id.id,
    #         'bed_type': post.get('bed_type'),
    #         'check_in_date_time': date_replace,
    #         'expected_length_of_stay': post.get('expected_length_of_stay'),
    #     })
    #     return request.render('hotel_management.booking_success_template')
    #
