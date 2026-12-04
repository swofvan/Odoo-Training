import json
from odoo import http
from odoo.http import request
from odoo.http.stream import content_disposition
from odoo.http.dispatcher import serialize_exception


from odoo.tools import html_escape

class XlsxReportController(http.Controller):
    """
    This is for the Xlsx report view.
    This handles HTTP requests and serves the Excel file.
    """


    @http.route('/xlsx_reports', type='http', auth='user', methods=['POST'], csrf=False)
    def get_report_xlsx(self, model, options, output_format, report_name):
        """
        It includes the report generation process
        """
        report_obj = request.env[model].with_user(request.session.uid)
        options = json.loads(options)
        token = 'dummy-because-api-expects-one'       # ---------------------------------------------- api_token

        try:
            if output_format == 'xlsx':
                response =  request.make_response(
                    None,
                    headers=[
                        ('Content-Type', 'application/vnd.ms-excel' ),
                        ('Content-Disposition', content_disposition(report_name + '.xlsx'))
                    ]
                )
                report_obj.get_xlsx_report(options, response)
            response.set_cookie('fileToken', token)
            return response

        except Exception as e:
            print('error: ', e)
            error = {}
            se = serialize_exception(e)
            print('error se: ', se)
            error = {
                'code': 200,
                'message': 'Odoo Server Error',
                'data': se
            }
            return request.make_response(html_escape(json.dumps(error)))
