# -*- coding: utf-8 -*-
{
    "name": "Enterprise Architecture",
    "name_ar": "البنية المؤسسية",
    "summary": "Enterprise architecture repository: strategy, business, beneficiary experience, applications, data, technology and cybersecurity layers with gaps, work packages and roadmap.",
    "description": "Standalone Enterprise Architecture management module for Odoo 18.",
    "version": "18.0.1.0.0",
    "category": "Productivity",
    "author": "Ejad Tech",
    "license": "LGPL-3",
    "depends": [
        "base",
        "mail"
    ],
    "data": [
        "security/ea_security.xml",
        "security/ir.model.access.csv",
        "data/ea_layer_data.xml",
        "data/ea_component_data.xml",
        "data/ea_entity_type_data.xml",
        "data/ea_relation_data.xml",
        "data/ea_color_data.xml",
        "views/strategy_views.xml",
        "views/business_views.xml",
        "views/cx_views.xml",
        "views/application_views.xml",
        "views/data_views.xml",
        "views/technology_views.xml",
        "views/security_views.xml",
        "views/roadmap_views.xml",
        "views/config_views.xml",
        "views/report_views.xml",
        "views/dashboard_views.xml",
        "views/settings_views.xml",
        "views/menus.xml"
    ],
    "assets": {
        "web.assets_backend": [
            "enterprise_architecture/static/src/dashboard/dashboard.js",
            "enterprise_architecture/static/src/dashboard/dashboard.xml",
            "enterprise_architecture/static/src/dashboard/dashboard.css",
            "enterprise_architecture/static/src/model_map/model_map.js",
            "enterprise_architecture/static/src/model_map/model_map.xml",
            "enterprise_architecture/static/src/model_map/model_map.css",
            "enterprise_architecture/static/src/navbar_fix.js"
        ]
    },
    "application": True,
    "installable": True,
    "icon": "/enterprise_architecture/static/description/icon.png"
}
