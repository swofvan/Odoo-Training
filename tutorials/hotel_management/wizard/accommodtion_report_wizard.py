import io
import json
import xlsxwriter

from odoo import models, fields
from datetime import datetime

from odoo.tools import pdf, json_default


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


    def get_report_data(self):

        """
        filtering data using SQL quarries based wizard form conditions.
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
            print('report: ', report)

        if self.to_date:
            report += f"""AND acc.create_date <= '{str(datetime.combine(self.to_date, datetime.max.time()))}'"""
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

        return data


    def action_report_wizard(self):

        """
        fetching data from get_report_data function.
        Then passing records as data
        """

        data = self.get_report_data()
        print('data pdf: ', data)

        pdf_report = self.env.ref('hotel_management.action_report_hotel_accommodation').report_action(None, data=data)
        pdf_report['close_on_report_download'] = True
        return pdf_report

    def action_xlsx_report(self):

        """
        fetching data from get_report_data function.
        then calling report action (js file).
        """

        data = self.get_report_data()
        print('data pdf: ', data)

        xlsx_report = {
            'type' : 'ir.actions.report',
            'data' : {
                # 'model' : 'hotel.management.accommodation',
                'model' : 'accommodation.report.wizard',
                'options' : json.dumps(data, default=json_default),
                'output_format' : 'xlsx',
                'report_name' : 'Hotel Accommodation Report',
            },
            'report_type' : 'xlsx',
        }
        xlsx_report['close_on_report_download'] = True
        return xlsx_report

    def get_xlsx_report(self, data, response):

        """
        it creates structure of xlsx file.
        """

        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {'in_memory': True})
        sheet = workbook.add_worksheet('data')

        cell_format = workbook.add_format(
            {
                'font_size' : '14px',
                'align' : 'center',
                'bg_color' : '#714B67',
                'color': 'white',
            }
        )

        search_data = workbook.add_format(
            {
                'font_size' : '12px',
                'align' : 'left',
            }
        )

        head = workbook.add_format(
            {
                'align' : 'center',
                'bold' : True,
                'font_size' : '20px',
                'bg_color' : '#714B67',
                'color': 'white',
            }
        )
        txt = workbook.add_format(
            {
                'font_size' : '12px',
                'align' : 'center',
            }
        )

        sheet.merge_range('A1:E2', 'Hotel Management Report', head)

        # sheet.write('A3', 'Date from:  ', search_field)
        # sheet.write('B3', 'Date to:  ', search_field)
        # sheet.write('C3', 'Guest Name:  ', search_field)

        if data['from_date'] is False:
            data['from_date'] = ""
        if data['to_date'] is False:
            data['to_date'] = ""

        sheet.write('A4', f"Date From:  {data['from_date']}", search_data)
        sheet.write('B4', f"Date to:  {data['to_date']}", search_data)

        if data['guest'] != "":
            sheet.write('C4', f"Guest Name:  {data['guest']}", search_data)

        sheet.write('A5', 'SL.No', cell_format)
        sheet.write('B5', 'Guest', cell_format)
        sheet.write('C5', 'Check-in', cell_format)
        sheet.write('D5', 'Check-out', cell_format)
        sheet.write('E5', 'State', cell_format)

        row = 5
        col = 0

        for record in data['report']:
            print("rec new: ", record)

            sheet.write(row, col, record['reference_seq'], txt)
            col += 1
            sheet.write(row, col, record['complete_name'], txt)
            col += 1
            sheet.write(row, col, record['check_in_date_time'], txt)
            col += 1
            sheet.write(row, col, record['check_out_date_time'], txt)
            col += 1
            sheet.write(row, col, record['state'], txt)
            row += 1
            col = 0

        workbook.close()
        output.seek(0)
        response.stream.write(output.read())
        output.close()
