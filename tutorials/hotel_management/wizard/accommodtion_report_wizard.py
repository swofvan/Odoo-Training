from odoo import models, fields
from datetime import datetime

class AccommodationReportWizard(models.TransientModel):

    """
    This model for getting accommodation data for report.
    """

    _name = 'accommodation.report.wizard'
    _description = 'Accommodation Report Wizard'

    accommodation_id = fields.Many2one('hotel.management.accommodation')

    guest_ids = fields.Many2many('res.partner', string='Guest',domain="[('is_hotel_guest', '=', True)]")
    from_date = fields.Date('From Date')
    to_date = fields.Date('To Date')
    status = fields.Selection([
        ('draft', 'Draft'),
        ('check_in', 'Check-In'),
        ('check_out', 'Check-Out'),
        ('cancelled', 'Cancelled')
    ])

    def action_report_wizard(self):

        """
        filtering data using SQL quarries based wizard form conditions.
        Then passing records as data
        """

        report = """
            SELECT acc.reference_seq, rp.complete_name, room.room_no, acc.check_in_date_time, acc.check_out_date_time, acc.expected_length_of_stay, acc.state, acc.cancelled_date
            FROM hotel_management_accommodation as acc
            INNER JOIN res_partner as rp ON acc.guest_id = rp.id
            INNER JOIN hotel_management_rooms as room ON acc.room_id = room.id
            WHERE acc.id <> 0
         """

        guest_name = ""

        if self.guest_ids:
            if len(self.guest_ids) > 1:
                report += f"""AND acc.guest_id IN {tuple(self.guest_ids.ids)} """

            else:
                report += f""" AND acc.guest_id = {self.guest_ids.id} """
                print('report: ', report)
                guest_name = self.guest_ids.complete_name

        if self.from_date:
            report += f"""AND acc.create_date >= '{str(datetime.combine(self.from_date, datetime.max.time()))}'"""
            # report += f"""AND acc.create_date >= '{str(self.from_date)}'"""
            print('report: ', report)

        if self.to_date:
            report += f"""AND acc.create_date <= '{str(datetime.combine(self.to_date, datetime.max.time()))}'"""
            # report += f"""AND acc.create_date <= '{str(self.to_date)}'"""
            print('report: ', report)

        if self.status:
            report += f"""AND acc.state = '{self.status}'"""
            print('report: ', report)

        self.env.cr.execute(report)
        final_report = self.env.cr.dictfetchall()
        print('\nfinal_report: ', final_report)

        data = {
            'report': final_report,
            'from_date': self.from_date,
            'to_date': self.to_date,
            'guest': guest_name
        }

        print('guest name: ', guest_name)

        print("dataaa: ", data)
        return self.env.ref('hotel_management.action_report_hotel_accommodation').report_action(None, data=data)
