from odoo import fields, models

class HotelManagementFoodItems(models.Model):
    _name = 'hotel.management.food.items'
    _description = 'Hotel Management Food Items'

    image = fields.Image('Image', store=True)
    name = fields.Char('Name', required=True)
    category_id = fields.Many2one('hotel.management.food.category', 'Category')
    price = fields.Float('Price', default=1)
    available_quantity = fields.Integer('Available Quantity')
    description = fields.Char('Description')

    order_id = fields.Many2one('hotel.management.food.order', 'Order')
    product_id = fields.Many2one('product.template', 'Product')

    quantity = fields.Integer('Quantity', default=1)

    company_id = fields.Many2one('res.company', 'Company', ondelete='cascade', default=lambda self: self.env.company)


    def action_open_food_order_line_wizard(self):

        """
        passing data to order line wizard
        """

        return {
            'type': 'ir.actions.act_window',
            'name': 'Food Order Wizard',
            'res_model': 'hotel.management.order.line.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_order_id': self.env.context.get('default_food_item_ids'),
                'food_item_id' : self.id,
                'price' : self.price,
                'line_total': self.price * self.quantity,
            },
        }


    def create_product_record(self):

        """
        this function for automated action.
        create and update product record based on food item.
        """

        if self.product_id:
            print('update is working')
            product =self.product_id.write({
                'name': self.name,
                'type': 'consu',
                'image_128': self.image,
                'list_price': self.price,
            })

        else:
            print('create is working')
            product = self.env['product.template'].create({
                'name': self.name,
                'type': 'consu',
                'image_128': self.image,
                'list_price': self.price,
            })
            self.product_id = product
        print('product: ', product)
        return product




    # def create_product_record(self):
    #
    #     """
    #     this function for automated action.
    #     create product record while creating food item.
    #     """
    #
    #     # record = self.env['hotel.management.food.items'].search([], order="create_date desc", limit=1)
    #     print("record self: ", self)
    #
    #     product = self.env['product.template'].create({
    #         'name': self.name,
    #         'type': 'consu',
    #         'image_128': self.image,
    #         'list_price': self.price,
    #     })
    #
    #     self.product_id = product
    #     return product
    #
    # def update_product_record(self):
    #     """
    #     this function for automated action.
    #     update product record while updating food item.
    #     """
    #
    #     # record = self.env['hotel.management.food.items'].search([], order="write_date desc", limit=1)
    #
    #     product = self.product_id.write({
    #         'name': self.name,
    #         'type': 'consu',
    #         'image_128': self.image,
    #         'list_price': self.price,
    #     })
    #     return product