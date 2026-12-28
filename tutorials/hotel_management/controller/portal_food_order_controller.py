from odoo import http
from odoo.http import request
from odoo.addons.portal.controllers.portal import CustomerPortal

class PortalFoodOrders(CustomerPortal):

    # def _render_portal(self, template, key):
    #     values = self._prepare_portal_layout_values()
    #
    #     food_orders = request.env['hotel.management.food.order'].search([])
    #
    #     values.update({
    #         'food_orders': food_orders,
    #     })
    #     return request.render(template, values)
    #
    #
    # @http.route(['/my/foodorders'], type='http', auth="user", website=True)
    # def portal_my_food_orders(self):
    #
    #     return self._render_portal(
    #         "hotel_management.portal_my_food_orders",
    #         'food_orders'   #key
    #     )

    def _render_portal(self, template, key):
        values = self._prepare_portal_layout_values()

        food_items = request.env['hotel.management.food.items'].search([])

        values.update({
            'food_items': food_items,
        })
        return request.render(template, values)


    @http.route(['/my/foodorders'], type='http', auth="user", website=True)
    def portal_my_food_orders(self):
                return self._render_portal(
            "hotel_management.portal_my_food_orders",
            'food_items'   #key
        )