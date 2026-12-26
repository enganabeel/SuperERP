{
    'name': "الدورات الحضورية",
    'version': '18.0.1.0.0',
    'category': 'Services/Training',
    'summary': "إدارة الدورات الحضورية: المقاعد والجلسات والحضور والشهادات والحجز عبر الموقع وقوائم البوابة",
    'description': "دورات حضورية/أونلاين بجلسات ومقاعد، حجز إلكتروني، بيانات سداد تُدخل يدويًا، سجل حضور، وإصدار شهادات يمكن استعراضها والتحقق منها من البوابة.",
    'author': "IBE",
    'depends': ['base', 'mail', 'portal', 'website', 'ibe_idea_bank'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/course_views.xml',
        'views/registration_views.xml',
        'views/session_certificate_views.xml',
        'views/company_views.xml',
        'views/menus.xml',
        'views/website_templates.xml',
        'views/portal_templates.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'ibe_training/static/src/css/ibe_training.css',
        ],
    },
    'application': True,
    'installable': True,
    'license': 'LGPL-3',
}
