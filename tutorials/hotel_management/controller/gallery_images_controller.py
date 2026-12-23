from odoo import http
from odoo.http import request

class RoomDetails(http.Controller):

    """
    fetching rooms details from rooms model. then passing the data to js file
    """

    @http.route('/gallery_images', auth="public", type='jsonrpc', website=True)
    def get_hotel_rooms(self):

        """
        fetching rooms details from gallery images model.
        then passing the data to js file
        """

        gallery = request.env['hotel.gallery.images'].sudo().search_read(
            [],
            fields=['image']
        )

        rooms_details = {
           'gallery': gallery,
        }
        return rooms_details