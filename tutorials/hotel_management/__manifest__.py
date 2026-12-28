{
    'name': "Hotel Management",
    'version': '20.0.1.2.2',
    'depends': ['base', 'web', 'account', 'website'],
    'author': "Peter Parker",
    'license': "LGPL-3",
    'description': "Hotel Management for Manage Rooms and Accommodation",
    # data files always loaded at installation
    'data': [

        "security/security.xml",
        "security/ir.access.csv",  # ---------------------- Security

        "data/ir_sequence_data.xml", # --------------------- accomadation sequence
        "data/hotel_management_demo.xml",

        "report/report_hotel_management_template.xml",
        "report/ir_actions_report.xml",

        "views/hotel_management_accommodation_view.xml",
        "views/hotel_management_rooms_view.xml",
        "views/hotel_management_rooms_facilities_view.xml",
        "views/hotel_management_hotel_facilities_view.xml",
        "views/hotel_management_food_category_view.xml",
        "views/hotel_management_food_items_view.xml",
        "views/hotel_management_food_order_view.xml",
        "views/hotel_management_guest_view.xml",
        "views/hotel_management_room_services_view.xml",
        "views/hotel_gallery_images_views.xml",
        "views/portal_templates.xml",

        "views/snippets/hotel_management_snippet_registration.xml",   # --------------------- hotel menu banner snippet template
        "views/snippets/hotel_menu_banner_snippet_template.xml", # ------------------------- snippet registrasion
        "views/snippets/room_booking_form_template.xml",
        "views/snippets/room_details_snippet.xml",
        "views/snippets/gallery_carousel_snippet.xml",

        "data/mail_template_data.xml",
        "data/ir_cron_data_view.xml",
        "data/base_automation_data.xml",
        "data/portal_entry_data.xml",

        "wizard/hotel_management_food_order_line_wizard_view.xml",
        "wizard/accommodtion_report_wizard_views.xml",

        "views/hotel_management_module_menu.xml",   # ------------------------------ menu
    ],
    # data files containing optionally loaded demonstration data
    'demo': [],

    "assets": {
        "web.assets_backend": [
            "hotel_management/static/src/js/action_manager.js",
        ],
        "web.assets_frontend": [
            "hotel_management/static/src/xml/room_data_template.xml",
            "hotel_management/static/src/xml/gallery_images_carousel_template.xml",

            "hotel_management/static/src/js/portal_food_order.js",
            "hotel_management/static/src/js/room_booking_form.js",
            "hotel_management/static/src/js/room_data_snippet.js",
            "hotel_management/static/src/js/gallery_images_carousel.js",
            "hotel_management/static/src/css/gallery_carousel.css",
        ],
    },
    'installable': True,
    'application': True,
}
