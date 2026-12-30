from odoo import http
from odoo.http import request
from odoo.addons.portal.controllers.portal import CustomerPortal

from odoo.fields import Command

class PortalFoodOrders(CustomerPortal):

    def _render_portal(self, template, key):
        values = self._prepare_portal_layout_values()

        food_items = request.env['hotel.management.food.items'].search([])

        values.update({
            'food_items': food_items,
        })
        # print('food_items: ', food_items)

        for i in food_items:
            print(i.name)
            print(i.price)

        return request.render(template, values)


    @http.route(['/my/foodorders'], type='http', auth="user", website=True)
    def portal_my_food_orders(self):
                return self._render_portal(
            "hotel_management.portal_my_food_orders",
            'food_items'
        )




    @http.route('/website/foodorder/create', type='jsonrpc', auth="public", csrf=True)
    def create_room_booking(self, **post, ):


        food_order = post.get('food_order')

        print('food_order', food_order)

        for order in food_order:
            print('names: ', order['name'])
            print('id: ', order['id'])
            print('price: ', order['price'])
            print('quantity: ', order['quantity'])

        # request.env['hotel.management.food.order'].sudo().create({
        #     'room_id': request.env.user.partner_id.id,
        #     'guest_id': post.get('bed_type'),
        #     'food_item_ids': [
        #         Command.link(int(item)) for line in post.get('food_order')
        #     ],
        #     'order_line_ids': [
        #         Command.create({
        #             'food_item_id': 'Task 2',
        #             'quantity': [role5.id, role4.id],
        #             'order_id': [role5.id, role4.id],
        #             'quantity': [role5.id, role4.id],
        #         }),
        #     ],
        #     'order_status': 'confirmed',
        # })