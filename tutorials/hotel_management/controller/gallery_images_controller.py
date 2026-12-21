from odoo import http
from odoo.http import request

class RoomDetails(http.Controller):

    """
    fetching rooms details from rooms model. then passing the data to js file
    """

    @http.route('/gallery_images', auth="public", type='jsonrpc', website=True)
    def get_hotel_rooms(self):

        """
        fetching rooms details from rooms model.
        changing facility_ids to facility names
        then passing the data to js file
        """

        gallery = request.env['hotel.gallery.images'].sudo().search_read(
            [],
            fields=['image']
        )

        # print("gallery: ", gallery)

        rooms_details = {
           'gallery': gallery,
        }
        return rooms_details