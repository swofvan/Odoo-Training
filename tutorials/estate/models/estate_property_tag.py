from odoo import fields, models

class EstatePropertyTag(models.Model):
    _name = 'estate.property.tag'
    _description = 'Estate Property Tag'
    _order = 'name'

    name = fields.Char('Tag', required=True)
    color = fields.Integer()

    _check_property_tag_uniq = models.Constraint(
        'unique (name)',
        'Property tag name must be unique'
    )