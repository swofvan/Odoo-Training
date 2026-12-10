from odoo import api, fields, models
# from odoo.fields import Command

class ResUsers(models.Model):
    _inherit = 'res.users'

    restricted_menu_ids = fields.Many2many('ir.ui.menu')