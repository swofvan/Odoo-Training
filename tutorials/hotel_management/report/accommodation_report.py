from odoo import models, api

class AccommodationReport(models.AbstractModel):
    """
        Accommodation Report
    """

    _name = 'report.hotel_management.report_hotel_accommodation'

    @api.model
    def _get_report_values(self, docids, data=None):
        """
        fetching data from wizard model then passing to template as docs
        """

        print('data: ', data)

        return {
            'docs' : data,
        }
