from odoo import http
from odoo.http import request

class RoomDetails(http.Controller):

    """
    fetching rooms details from rooms model. then passing the data to js file
    """

    @http.route('/room_details', auth="public", type='jsonrpc', website=True)
    def get_hotel_rooms(self):

        """
        fetching rooms details from rooms model.
        changing facility_ids to facility names
        then passing the data to js file
        """

        rooms = request.env['hotel.management.rooms'].sudo().search_read(
            [],
            fields=['room_no', 'room_image', 'bed_type', 'rate', 'facility_ids'])

        for room in rooms:
            fec_list = []
            for data in request.env['hotel.management.rooms.facilities'].sudo().search_read([('id', 'in', room['facility_ids'])], ['name']):
                print('data :' , data)

                for fec in room['facility_ids']:
                    print("fec: ", fec)
                    if fec == data['id']:
                        fec_list.append(data['name'])

            room['facility_ids'] = fec_list

        rooms_details = {
           'rooms': rooms,
        }
        return rooms_details