# Part of the IBE project. Licensed under LGPL-3.
{
    'name': "Payment Provider: Moyasar",
    'version': '1.0',
    'category': 'Accounting/Payment Providers',
    'sequence': 350,
    'summary': "Accept mada, cards and other Moyasar methods in SAR through Moyasar hosted invoices.",
    'description': "Payment provider for Odoo 18 using the Moyasar hosted invoice page (redirect flow).",
    'depends': ['payment'],
    'data': [
        'views/payment_moyasar_templates.xml',
        'views/payment_provider_views.xml',
        'data/payment_provider_data.xml',
    ],
    'post_init_hook': 'post_init_hook',
    'uninstall_hook': 'uninstall_hook',
    'application': False,
    'license': 'LGPL-3',
}
