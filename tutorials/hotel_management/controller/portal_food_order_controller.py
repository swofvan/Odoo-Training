# from odoo import http
from odoo.http import request
from odoo.addons.portal.controllers.portal import CustomerPortal

class FoodOrderPortal(CustomerPortal):
    def _portal_food_order(self, counters):

        food_orders = self.env['hotel.management.food.order'].sudo().search_read(
            [],
            fields=['room_id', 'guest_id', 'food_category_ids', 'food_item_ids', 'food_total', 'food_order_total'])


