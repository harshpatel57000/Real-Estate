{
    'name': 'Estate',
    'version': '1.0',
    'category': 'Real Estate',
    'summary': 'Manage real estate properties',
    'description': 'A beginner real estate management module.',

    'depends': ['base'],

    'data': [
    'security/ir.model.access.csv',
    'views/estate_property_views.xml',
    'views/estate_property_type_views.xml',
    'views/estate_menus.xml',
    ],

    'installable': True,
    'application': True,
}