{
    'name': "Estate",
    'version': '1.0',
    'depends': ['base'],
    'author': "New Author",
    'description': """
    Real Estate
    """,
    # data files always loaded at installation
    'data': [
        'security/ir.access.csv',

        'views/estate_property_views.xml',
        'views/estate_property_type.xml',
        'views/estate_property_tag.xml',

        'views/estate_property_menu.xml',

    ],
    # data files containing optionally loaded demonstration data
    'demo': [
        # 'demo/demo_data.xml',
    ],
    'installable': True,
    'application': True,
}
