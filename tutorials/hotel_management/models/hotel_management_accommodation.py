from odoo import fields, models, api
from dateutil.relativedelta import relativedelta
from datetime import datetime
from odoo.fields import Command
from odoo.exceptions import UserError


class HotelManagementAccommodation(models.Model):
    _name = 'hotel.management.accommodation'
    _description = 'Hotel Management Accommodation'
    _rec_name = 'reference_seq'
    _order = 'check_in_date_time desc'

    reference_seq = fields.Char("Reference", default=lambda self: self.env._('New'), copy=False, readonly=True)
    guest_id = fields.Many2one('res.partner', string='Guest', required=True, domain="[('is_hotel_guest', '=', True)]")
    no_of_guests = fields.Integer("No of Guests", required=True, default=1)
    additional_guest_ids = fields.One2many("hotel.management.guest",'additional_guest_id', string="Additional Guest Details", readonly=False)

    check_in_date_time = fields.Datetime("Check In Date", required=True)
    check_out_date_time = fields.Datetime("Check Out Date", compute='_compute_check_out_date', inverse='_inverse_check_out_date', store=True)
    check_out_date_only = fields.Date(compute='_compute_check_out_date', inverse='_inverse_check_out_date', store=True, string='Check-out Date')

    bed_type = fields.Selection([
        ('single', 'Single'),
        ('double', 'Double'),
        ('dormitory', 'Dormitory'),
    ],
        string='Bed Type'
    )

    company_id = fields.Many2one('res.company', 'Company', ondelete='cascade', default=lambda self: self.env.company)

    facility_ids = fields.Many2many('hotel.management.rooms.facilities', 'Facilities')
    room_id = fields.Many2one('hotel.management.rooms', string='Room', readonly=False, store=True)
    hotel_facility_ids = fields.Many2many('hotel.management.hotel.facilities','Accommodation_Hotel_Facilities' ,string='Hotel Facilities')
    hotel_facility_total = fields.Float("Hotel Facility Total", compute='_compute_hotel_facility_total', store=True)

    state = fields.Selection([
        ('draft', 'Draft'),
        ('check_in', 'Check-In'),
        ('check_out', 'Check-Out'),
        ('cancelled', 'Cancelled')
    ],
    default='draft', string='State')

    cancelled_date = fields.Date('Cancelled Date')

    id_proof = fields.Binary("ID Proof")
    expected_length_of_stay = fields.Integer("Expected Length of Stay (days)", required=True, default=1)

    days_of_stay = fields.Integer(default=0)

    order_ids = fields.One2many('hotel.management.food.order','room_id')
    invoice_ids = fields.Many2many('account.move',  string='Invoice', store=True, copy=False)

    count_of_invoice = fields.Integer(compute='_compute_count_of_invoice', store=False)

    payment_ids = fields.One2many('hotel.management.payment','accommodation_id', string='Payment', store=True)
    # payment_ids = fields.One2many('hotel.management.payment','accommodation_id', string='Payment', compute='_compute_hotel_facility_payments', store=True)

    total_invoice_amount = fields.Float("Total Invoice Amount", compute='_compute_total_invoice_amount', store=True)
    payment_status = fields.Boolean("Payment State", default=False, compute='_compute_payment_status', store=False)

    restaurant_expense = fields.Float('Restaurant_Expense', compute='_compute_restaurant_expense', store=True)

    company_id = fields.Many2one(comodel_name="res.company", required=True, index=True, default=lambda self: self.env.company)
    active = fields.Boolean("Is Archived", default=True)

    @api.model_create_multi
    def create(self, vals):
        """
        creating sequence reference for accommodation
        """
        for val in vals:
            if val.get('reference_seq', self.env._('New')) == self.env._('New'):
                val['reference_seq'] = self.env['ir.sequence'].next_by_code('hotel.management.accommodation')
                return super(HotelManagementAccommodation, self).create(vals)

    @api.depends('expected_length_of_stay', 'check_in_date_time')
    def _compute_check_out_date(self):
        """
        calculating check-out date with expected length of stay
        """

        for record in self:
            if record.check_in_date_time:
                record.check_out_date_time = record.check_in_date_time + relativedelta(days=record.expected_length_of_stay)
                record.check_out_date_only = record.check_out_date_time.date()
            else:
                record.check_in_date_time = datetime.today()
                record.check_out_date_time = record.check_in_date_time + relativedelta(days=record.expected_length_of_stay)
                record.check_out_date_only = record.check_out_date_time.date()

    @api.depends('check_out_date_time')
    def _inverse_check_out_date(self):
        for record in self:
            if record.check_in_date_time:
                record.expected_length_of_stay = (record.check_out_date_time.date() - record.check_in_date_time.date()).days
                record.check_out_date_only = record.check_out_date_time.date()
            else:
                record.check_in_date_time = datetime.today()
                record.expected_length_of_stay = (record.check_out_date_time.date() - record.check_in_date_time.date()).days
                record.check_out_date_only = record.check_out_date_time.date()

    def action_check_in_accommodation(self):
        """
        function for check in button
        checking guest address and room service status.
        state changing to check-in, setting check-in date time,
        If id proof is missing, it shows an error.
        Checking guest count matches listed guest details. if not shows a error.
        creating a record to payment model
        """

        for service in self.room_id.room_service_ids:
                if service.status != 'done':
                    raise UserError('Room Service is Pending')

        if not self.guest_id.street or not self.guest_id.city or not self.guest_id.state_id or not self.guest_id.zip or not self.guest_id.country_id:
            print('error working')
            raise UserError('Please Complete Guest Address such as: Street, Zip, City, State and Country')

        # elif self.room_id.state == 'not_available':
        #     raise UserError('This room is Not Available')

        else:
            self.check_in_date_time = datetime.today()
            self.state = 'check_in'
            self.room_id.state = 'not_available'

            if not self.id_proof:
                raise UserError('Please attach ID Proof')

            if self.no_of_guests-1 != len(self.additional_guest_ids):
                raise UserError('Please provide all guest details')


            self.env['hotel.management.payment'].create({
                'name': 'Room Rent',
                'description': f'Room No {self.room_id.room_no} for {self.expected_length_of_stay} Days',
                'units': 'Days',
                'quantity': self.expected_length_of_stay,
                'unit_price': self.room_id.rate,
                'subtotal': self.expected_length_of_stay * self.room_id.rate + self.order_ids.food_total,
                'accommodation_id': self.id,
            })

            if self.hotel_facility_ids:
                for facility in self.hotel_facility_ids:
                    payment = self.env['hotel.management.payment'].create({
                        'name': facility.name,
                        'description': f'{facility.name} for {self.expected_length_of_stay} Days',
                        'units': 'Days',
                        'quantity': self.expected_length_of_stay,
                        'unit_price': facility.price,
                        'subtotal': facility.price * self.expected_length_of_stay,
                        'accommodation_id': self._origin.id,
                        'hotel_facility_id': facility.id,
                    })
                    if payment:
                        if type(payment.hotel_facility_id) == int:
                            self.payment_ids += payment


    def _update_days_of_stay(self):

        """
        Automated method that for update count of days. for cron.
        """
        self.days_of_stay = 1
        for record in self.env['hotel.management.accommodation'].search([('state', '=', 'check_in')]):
            if record.check_in_date_time.date() > relativedelta(days=1):
                record.days_of_stay += 1


    @api.depends('order_ids.order_status')
    def _compute_restaurant_expense(self):
        """
        calculating total restaurant expense
        """

        food_exp = []
        for record in self:
            for order in record.order_ids:
                if record.order_ids:
                    food_exp.append(order.food_order_total)
                else:
                    record.restaurant_expense = 0
            record.restaurant_expense = sum(food_exp)

    @api.depends('hotel_facility_ids')
    def _compute_hotel_facility_total(self):
        """
        calculating hotel facility total amount
        """
        fec_expence = []
        for record in self.hotel_facility_ids:
            if record:
                fec_expence.append(record.price)
        else:
            self.hotel_facility_total = 0
        self.hotel_facility_total = sum(fec_expence)



    def action_check_out_accommodation(self):
        """
        function for check-out button,
        setting check-out date time, change status to check-out.
        creating an invoice
        """

        self.check_out_date_time = datetime.today()
        self.state = 'check_out'
        self.room_id.state = 'available'
        self.check_out_date_only = self.check_out_date_time.date()

        self.ensure_one()

        self.env['hotel.management.room.services'].create({
            'name': 'room_service_' + self.reference_seq,
            'room_id': self.room_id.id,
        })

        # invoice = self.env['account.move'].create({
        #     'move_type' : 'out_invoice',
        #     'partner_id' : self.guest_id.id,
        #     'invoice_date' : self.check_out_date_time,
        #     'invoice_origin' : self.reference_seq,
        #     'invoice_line_ids' : [
        #         Command.create(
        #             {
        #             'name' : 'Room Rent',
        #             'quantity' : self.days_of_stay,
        #             'price_unit' : self.room_id.rate,
        #             }
        #         ),
        #         Command.create(
        #             {
        #                 'name': 'Restaurant Expense',
        #                 'quantity': 1,
        #                 'price_unit': self.restaurant_expense,
        #             }
        #         ),
        #         Command.create(
        #             {
        #                 'name': 'Hotel Facility Expenses',
        #                 'quantity': 1,
        #                 'price_unit': self.hotel_facility_total,
        #             }
        #         )
        #     ],
        # })

        invoice = self.env['account.move'].create({
            'move_type': 'out_invoice',
            'partner_id': self.guest_id.id,
            'invoice_date': self.check_out_date_time,
            'invoice_origin': self.reference_seq,
            'invoice_line_ids': [
                Command.create(
                    {
                        'name': line.name,
                        'quantity': line.quantity,
                        'price_unit': line.unit_price,
                    }
                ) for line in self.payment_ids
            ],
        })

        self.invoice_ids = invoice

        return {
            'name' : 'Accommodation invoice',
            'type' : 'ir.actions.act_window',
            'res_model' : 'account.move',
            'res_id': invoice.id,
            'view_mode': 'form',
            'target': 'current',
        }

    def action_cancel_accommodation(self):
        """
        for cancel button, state changing to 'cancelled'.
        storing cancelled date for scheduled action
        """
        self.state = 'cancelled'
        self.cancelled_date = datetime.today().date()


    @api.depends('invoice_ids')
    def _compute_payment_status(self):
        """
        checking payment state is paid or not. if paid changing payment_status value.
        it is for setting invisible condition
        """
        for record in self:
            if record.invoice_ids:
                if record.invoice_ids.payment_state == 'paid':
                    record.payment_status = True
                else:
                    record.payment_status = False
            else:
                record.payment_status = False

    @api.onchange('invoice_ids')
    def _compute_count_of_invoice(self):
        """
        get the count of invoice
        """
        if self.invoice_ids:
            self.count_of_invoice = len(self.invoice_ids)
        else:
            self.count_of_invoice = 0

    # @api.readonly
    # def action_view_invoice(self, invoices=False):
    #     """
    #     this function for invoice stat button.
    #     fetching related invoices and setting the view
    #      """
    #
    #     if not invoices:
    #         invoices = self.mapped('invoice_ids')
    #     action = self.env["ir.actions.actions"]._for_xml_id("account.action_move_out_invoice_type")
    #
    #     if len(invoices) > 1:
    #         list_view = [(self.env.ref("account.view_move_tree").id, "list")]
    #         action["domain"] = list_view + [("id", "in", invoices.ids)]
    #
    #     elif len(invoices) == 1:
    #         form_view = [(self.env.ref("account.view_move_form").id, "form")]
    #         if "views" in action:
    #             action["views"] = form_view + [
    #                 (state, view) for state, view in action["views"] if view != "form"
    #             ]
    #         else:
    #             action["views"] = form_view
    #         action["res_id"] = invoices.id
    #     else:
    #         action = {"type": "ir.actions.act_window_close"}
    #
    #     return action


    def action_view_invoice(self):
        """
        this function for invoice stat button.
        fetching related invoices
         """

        return {
            'name': 'Invoice',
            'type': 'ir.actions.act_window',
            'res_model': 'account.move',
            'view_mode': 'list,form',
            'target': 'current',
            'domain': [('id', '=', self.invoice_ids.id)],
            'context': {'create': False},
        }


    def action_view_orders(self):
        """
        this function for orders stat button.
        fetching related food orders
         """

        return {
            'name': 'Food Orders',
            'type': 'ir.actions.act_window',
            'res_model': 'hotel.management.food.order',
            'view_mode': 'list,form',
            'target': 'current',
            'domain': [('room_id', '=', self.id)],
        }

    def _checkout_reminder_mail(self):
        """
        for check out reminder mail cron/ Scheduled action.
        fetching check-in accommodation records, if today is the check-out date sending a mail
        """
        accommodation_records = self.env['hotel.management.accommodation'].search([('state', '=', 'check_in')])
        for record in accommodation_records:
            if record.check_out_date_only == datetime.today().date():
                print("mail send")
                print("record.guest_id: ", record.guest_id.email)
                mail_template = self.env.ref("hotel_management.mail_template_check_out_reminder")
                email_values = {'email_to': record.guest_id.email}
                mail_template.send_mail(self.id, force_send=True, email_values=email_values)

    def _auto_archive(self):
        """
        for auto archive cron/Scheduled action.
        fetching cancelled accommodation records, if cancelled date is 2 days before, set to archive
        """

        accommodation_records = self.env['hotel.management.accommodation'].search([('cancelled_date', '=', datetime.today().date() - relativedelta(days=2))])
        accommodation_records.active = False


    # @api.depends('hotel_facility_ids')
    # def _compute_hotel_facility_payments(self):
    #     """
    #     creating payment lines while selecting hotel facilities.
    #     """
    #     print('self: ', self)
    #     self.payment_ids = False
    #     if self.hotel_facility_ids:
    #         for facility in self.hotel_facility_ids:
    #
    #             payment = self.env['hotel.management.payment'].create({
    #                 'name': facility.name,
    #                 'description': f'{facility.name} for {self.expected_length_of_stay} Days',
    #                 'units': 'Days',
    #                 'quantity': self.expected_length_of_stay,
    #                 'unit_price': facility.price,
    #                 'subtotal': facility.price * self.expected_length_of_stay,
    #                 'accommodation_id': self._origin.id,
    #                 'hotel_facility_id': facility.id,
    #             })
    #
    #             if payment:
    #                 if type(payment.hotel_facility_id) == int:
    #                     self.payment_ids += payment


    @api.depends('payment_ids', 'room_id', 'expected_length_of_stay', 'restaurant_expense')
    def _compute_total_invoice_amount(self):
        """
        calculating total invoice amount for display total amount in xml
        """
        payment_subtotals = []
        for record in self:
            # record.total_invoice_amount = record.restaurant_expense + (record.room_id.rate * record.expected_length_of_stay)
            for payment in record.payment_ids:
                if record.payment_ids:
                    payment_subtotals.append(payment.subtotal)
                else:
                    record.total_invoice_amount = 0
            record.total_invoice_amount = sum(payment_subtotals)