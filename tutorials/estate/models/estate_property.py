from odoo import models, fields, api
from dateutil.relativedelta import relativedelta
from datetime import datetime
from odoo.exceptions import UserError
from odoo.tools.float_utils import float_compare, float_is_zero

class EstateProperty(models.Model):
    _name = 'estate.property'
    _description = 'Real Estate Property'
    _order = 'id desc'

    def available_date(self):
        today = datetime.today()
        day_after_3_months = today + relativedelta(months=3)
        return day_after_3_months

    name = fields.Char('Property Name', required=True, translate=True)
    description = fields.Text('Property Description', translate=True)
    postcode = fields.Char('Property Postcode')
    date_availability = fields.Datetime('Date Availability', default=available_date)
    expected_price = fields.Float('Expected Price', copy=False)
    selling_price = fields.Float('Selling Price', readonly=True, copy=False)
    bedrooms = fields.Integer('Bedrooms', default=2 )
    living_area = fields.Integer('Living Area (sqm)')
    facades = fields.Integer('Facades')
    garage = fields.Boolean('Garage')
    garden = fields.Boolean('Garden')
    garden_area = fields.Integer('Garden Area (sqm)')
    garden_orientation = fields.Selection(
        string = 'Garden Orientation',
        selection = [
            ('north','North'),
            ('south','South'),
            ('east','East'),
            ('west','West')
        ])
    active = fields.Boolean('Active', default=False)
    state = fields.Selection([
        ('new', 'New'),
        ('offer received', 'Offer Received'),
        ('offer accepted', 'Offer Accepted'),
        ('sold', 'Sold'),
        ('cancelled', 'Cancelled')
    ],
        string='State', required=True, default='new')

    property_type_id = fields.Many2one('estate.property.type', 'Property Type')
    salesman_id = fields.Many2one('res.users','Salesman', index=True, tracking=True, default=lambda self: self.env.user)
    buyer_id = fields.Many2one('res.partner', 'Buyer', index=True, tracking=True, copy=False)
    tag_id = fields.Many2many('estate.property.tag', 'Tags')

    offer_ids = fields.One2many("estate.property.offer", "property_id", string="Offers")

    total_area = fields.Integer('Total Area (sqm)', compute='_compute_total_area')

    best_price = fields.Float('Best Offer', copy=False, default=0.0, compute='_compute_best_price')

    @api.depends('living_area', 'garden_area')
    def _compute_total_area(self):
        for area in self:
            area.total_area = area.living_area + area.garden_area

    @api.constrains('selling_price')
    def _check_price(self):
        for offer in self:
            percentage = offer.expected_price * .90
            if float_is_zero(offer.selling_price, precision_digits=2):
                raise UserError("Price cannot be zero")

            elif float_compare(offer.selling_price, percentage, precision_digits=2) < 0:
                raise UserError("Selling price cannot be lower than 90% of the expected price")

    # @api.depends('offer_ids')(
    # def _compute_best_price(self):
    #     self.best_price = 0
    #     for estate in self:
    #         best =[]
    #         type(estate.offer_ids)
    #         for offer in estate.offer_ids:
    #             best.append(offer.price)
    #         estate.best_price = max(best)

    @api.depends('offer_ids')
    def _compute_best_price(self):
        # for offer in self:
        #     if offer.offer_ids:
        #         self.state = 'offer received'
        #         print(offer.offer_ids)
        #         offer.best_price = offer.selling_price
        self.best_price = 0
        for estate in self:
            if estate.offer_ids:
                estate.best_price = max(estate.offer_ids.mapped('price'))

    @api.onchange('garden')
    def _onchange_garden(self):
        if self.garden:
            self.garden_area = 10
            self.garden_orientation = 'north'
        else:
            self.garden_area = 0
            self.garden_orientation = None

    def cancel_property(self):
        for estate in self:
            if estate.state == 'sold':
                raise UserError("Sold property cannot be cancel")
            elif estate.state == 'cancelled':
                raise UserError("This property already cancelled")
            else:
                estate.state = 'cancelled'

    def sold_property(self):
        for estate in self:
            if estate.state == 'cancelled':
                raise UserError("Cancelled property cannot be sold")
            elif estate.state == 'sold':
                raise UserError("This property already sold")
            else:
                estate.state = 'sold'

# ----------------------------------------------------------------------------------- constraints

    _check_neg_expected_price = models.Constraint(
        'check(expected_price >= 0)',
        'expected price must be strictly positive'
    )



