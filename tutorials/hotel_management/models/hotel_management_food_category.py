from odoo import fields, models

class HotelManagementFoodCategory(models.Model):
    _name = 'hotel.management.food.category'
    _description = 'Hotel Management Food Category'

    name = fields.Char('Name',required=True)
    company_id = fields.Many2one('res.company', 'Company', ondelete='cascade', default=lambda self: self.env.company)