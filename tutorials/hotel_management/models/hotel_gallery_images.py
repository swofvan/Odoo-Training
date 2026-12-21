from odoo import fields, models

class HotelGalleryImages(models.Model):
    _name = 'hotel.gallery.images'
    _description = 'Gallery Images'

    image = fields.Image('Gallery Image')
    company_id = fields.Many2one('res.company', 'Company', ondelete='cascade', default=lambda self: self.env.company)
