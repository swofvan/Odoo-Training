from odoo import fields, models, api
from dateutil.relativedelta import relativedelta

from odoo.exceptions import UserError, ValidationError


class EstatePropertyOffer(models.Model):
    _name = 'estate.property.offer'
    _description = 'Estate Property Offer'
    _order = 'price desc'

    price = fields.Float('Price')
    status = fields.Selection([
        ('accepted', 'Accepted'),
        ('refused', 'Refused')
    ],
        string='Status', copy=False
    )

    validity = fields.Integer('Validity', default=7)
    date_deadline = fields.Datetime('Offer Deadline', compute='_compute_date_deadline', inverse='_inverse_date_deadline', readonly=False, store=True)

    partner_id = fields.Many2one('res.partner', required=True)
    property_id = fields.Many2one('estate.property', required=True, hidden=True)
    property_type_id = fields.Many2one('estate.property.type', related='property_id.property_type_id', store=True)

    _check_offer_price = models.Constraint(
        'check(price >= 0)',
        'Offer price must be positive'
    )

    # @api.onchange('price')
    # def print_status(self):
    #     print(self.status)


    @api.onchange('validity')
    def _compute_date_deadline(self):
        for date in self:
            if date.create_date:
                date.date_deadline = date.create_date + relativedelta(days=date.validity)
            else:
                date.create_date = fields.Datetime.today()
                date.date_deadline = date.create_date + relativedelta(days=date.validity)

    @api.onchange('date_deadline')
    def _inverse_date_deadline(self):
        for date in self:
            if date.create_date:
                date.validity =  (date.date_deadline.date() - date.create_date.date()).days
            else:
                date.create_date = fields.Datetime.today()
                date.validity =  (date.date_deadline.date() - date.create_date.date()).days

    def accept_offer(self):
        for offer in self:
            if offer.status == 'accepted':
                raise UserError("Offer already accepted")
            if offer.status == 'refused':
                raise UserError("Offer already refused")
            else:
                offer.status = 'accepted'
                offer.property_id.state = 'offer accepted'

                offer.property_id.selling_price = offer.price
                offer.property_id.buyer_id = offer.partner_id

                other_offer = offer.property_id.offer_ids - offer
                other_offer.status = 'refused'


    def refuse_offer(self):
        for offer in self:
            if offer.status == 'refused':
                raise UserError("Offer already refused")
            if offer.status == 'accepted':
                raise UserError("Offer already accepted")
