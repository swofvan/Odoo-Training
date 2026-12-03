from odoo import models

class Customer(models.Model):
    _inherit = 'res.partner'

    def action_round_off_invoice(self):

        """
        fetching invoices of a partner that in 'draft' stage,
        checking the total amount int or float, if float value,
        the amount is rounding with round() method.
        creating an invoice line to called "Round Off" with the difference value.
        """

        invoices = self.mapped(lambda inv: inv.invoice_ids.filtered(lambda i: i.status_in_payment == 'draft'))

        for invoice in invoices:

            total_amount = invoice.amount_total_in_currency_signed
            round_off_amount = 0

            if total_amount != int(total_amount):
                round_off_amount = round(total_amount)

                invoice.invoice_line_ids.create({
                    'move_id': invoice.id,
                    'name': 'Round Off',
                    'quantity': 1,
                    'price_unit': round_off_amount - total_amount,
                })

