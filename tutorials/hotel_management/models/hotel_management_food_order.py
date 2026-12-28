from odoo import fields, models, api
from datetime import datetime


class HotelManagementFoodOrder(models.Model):
    _name = 'hotel.management.food.order'
    _inherit = ['portal.mixin']
    _description = 'Hotel Management Food Order'
    _rec_name = 'room_id'

    room_id = fields.Many2one('hotel.management.accommodation', string='Booking ID', required=True, ondelete="cascade", default=lambda self: self.env.context.get('active_id'))
    guest_id = fields.Many2one('res.partner', string='Guest', readonly=False)
    order_date = fields.Datetime(string='Order Date', default=datetime.now(), required=True)

    food_category_ids = fields.Many2many('hotel.management.food.category', string='Categories')
    food_item_ids = fields.Many2many('hotel.management.food.items', string='Food Items')

    company_id = fields.Many2one('res.company', 'Company', ondelete='cascade', default=lambda self: self.env.company)

    order_line_ids = fields.One2many(
        comodel_name="hotel.management.food.order.lines",
        inverse_name="order_id",
        string="Order Lines",
    )

    order_status = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
    ],
        default='draft',
        string='Status',
        copy=False,
    )

    food_total = fields.Float('Sub Total', default=0, compute='action_confirm_order')
    food_order_total = fields.Float('Food Order Total', default=0, compute='_compute_food_order_total')
    payment_ids = fields.One2many('hotel.management.payment', 'order_id', string='Payments')

    @api.onchange('room_id')
    def _onchange_guest_id(self):
        """
        set guest for food order based on room
        """
        if self.room_id:
            self.guest_id = self.room_id.guest_id
        else:
            self.room_id = None

    @api.onchange('food_category_ids')
    def _onchange_food_category(self):
        """
        Filtering food items based on food category
        """
        if self.food_category_ids:
            self.food_item_ids = self.env['hotel.management.food.items'].search([('category_id', 'in', self.food_category_ids)])
        else:
            self.food_item_ids = self.env['hotel.management.food.items'].search([])

    @api.depends('order_line_ids.line_total')
    def _compute_food_order_total(self):
        self.food_order_total = 0
        for record in self:
            for order in record.order_line_ids:
                if order:
                    record.food_order_total += order.line_total
                    print('food order total: ', record.food_order_total)
                else:
                    record.food_order_total = 0


    def action_confirm_order(self):

        """
        conforming the food order,
        creating a record to payment model
        """

        self.order_status = 'confirmed'

        for order in self:
            self.env['hotel.management.payment'].create({
                'name': 'Food Order',
                'description': f'Order {order.id} on {order.order_date}',
                'units': 'Unit',
                'quantity': 1,
                'unit_price': order.food_order_total,
                'subtotal': order.food_order_total,
                'order_id': order.id,
                'accommodation_id': order.room_id.id,
            })

    def _compute_access_url(self):
        super(HotelManagementFoodOrder, self)._compute_access_url()
        for order in self:
            order.access_url = '/my/foodorder/%s' % (order.id)