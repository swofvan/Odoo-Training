from odoo import models

class IrUiMenu(models.Model):
    _inherit = 'ir.ui.menu'

    def _load_menus_blacklist(self):
        """
        fetched menus with domain.
        fetched restricted menus from res.users model.
        restricted menus added to the blacklist.
        """

        res = super()._load_menus_blacklist()

        for menu in self.env['ir.ui.menu'].search(['|', ('group_ids', '=', False), ('group_ids', 'in', self.env.user.all_group_ids)]):
            if menu in self.env.user.restricted_menu_ids:
                res.append(menu.id)

        return res
