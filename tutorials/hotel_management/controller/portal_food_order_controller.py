from odoo import http
from odoo.http import request
from odoo.addons.portal.controllers.portal import CustomerPortal

from odoo.fields import Command


class PortalFoodOrders(CustomerPortal):

    @http.route(['/my/foodorders'], type='http', auth="user", website=True)
    def portal_my_food_orders(self):
                return self._render_portal(
            "hotel_management.portal_my_food_orders",
            'food_items'
        )


    def _render_portal(self, template, key):
        values = self._prepare_portal_layout_values()

        food_items = request.env['hotel.management.food.items'].search([])

        values.update({
            'food_items': food_items,
        })
        for i in food_items:
            print(i.name)
            print(i.price)

        return request.render(template, values)

    @http.route('/website/foodorder/create', type='jsonrpc', auth="public", csrf=True)
    def create_room_booking(self, **post, ):

        food_order = post.get('food_order')

        accommodation = request.env['hotel.management.accommodation'].search([
            ('guest_id', '=', request.env.user.partner_id.id)
        ])

        if accommodation.room_id.id:

            order_record = request.env['hotel.management.food.order'].sudo().create({
                'room_id': accommodation.room_id.id,
                'guest_id': request.env.user.partner_id.id,
                'food_item_ids': [
                    Command.link(int(item['id'])) for item in food_order
                ],
                # 'order_line_ids' : Command.create(order_lines),
                'order_status': 'confirmed',
            })

            print("order_record: ", order_record)

            for order in food_order:
                print('names: ', order['name'])
                print('id: ', order['id'])
                print('price: ', order['price'])
                print('quantity: ', order['quantity'])

                request.env['hotel.management.food.order.lines'].create({
                    'order_id' : order_record.id,
                    'food_item_id': order['id'],
                    'quantity': order['quantity'],
                    'line_total': float(order['price']) * int(order['quantity'])
                })

