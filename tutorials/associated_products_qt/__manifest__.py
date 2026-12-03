{
    'name': "Associated Products",
    'version': '20.0.1.2.2',
    'depends': ['base', 'sale'],
    'author': "Peter Parker",
    'license': "LGPL-3",
    'description': "Associated Products (Quick Task)",

    'data': [
        "views/customer_views.xml",
        "views/sale_order_views.xml",
    ],
    # data files containing optionally loaded demonstration data
    'demo': [
    ],
    'installable': True,
    # 'application': True,
}
