from odoo import http
from odoo.http import request

class RoomDetails(http.Controller):

   @http.route('/room_details', auth="public", type='jsonrpc', website=True)
   def get_hotel_rooms(self):
       rooms = request.env['hotel.management.rooms'].sudo().search_read([], fields=['room_no', 'room_image', 'bed_type', 'rate', 'facility_ids']
       )

       rooms_details = {
           'rooms': rooms,
       }
       return rooms_details