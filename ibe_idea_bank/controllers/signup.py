import re

from odoo import _
from odoo.exceptions import UserError
from odoo.http import request

from odoo.addons.auth_signup.controllers.main import AuthSignupHome
from odoo.addons.ibe_idea_bank.models import const

EXTRA_TEXT_FIELDS = (
    'ibe_organization', 'ibe_job_title', 'ibe_specialization', 'ibe_linkedin',
    'ibe_interests', 'ibe_bio', 'phone', 'city',
)
EXTRA_SELECTION_FIELDS = {
    'ibe_member_type': const.MEMBER_TYPES,
    'ibe_gender': const.GENDERS,
    'ibe_education_level': const.EDUCATION_LEVELS,
    'ibe_source': const.SOURCES,
}
REQUIRED_FIELDS = {
    'phone': "رقم الجوال",
    'ibe_member_type': "صفة المبتكر",
    'ibe_gender': "الجنس",
    'ibe_nationality_id': "الجنسية",
    'country_id': "دولة الإقامة",
    'city': "المدينة",
    'ibe_education_level': "المؤهل العلمي",
    'ibe_specialization': "التخصص",
}


class IbeAuthSignupHome(AuthSignupHome):

    def get_auth_signup_qcontext(self):
        qcontext = super().get_auth_signup_qcontext()
        countries = request.env['res.country'].sudo().search([])
        qcontext.update({
            'ibe_countries': countries,
            'ibe_default_country': request.env.ref('base.sa', raise_if_not_found=False),
            'ibe_member_types': const.MEMBER_TYPES,
            'ibe_genders': const.GENDERS,
            'ibe_education_levels': const.EDUCATION_LEVELS,
            'ibe_sources': const.SOURCES,
        })
        return qcontext

    def _prepare_signup_values(self, qcontext):
        values = super()._prepare_signup_values(qcontext)
        # الدعوات عبر الرمز لا تحتاج للبيانات التفصيلية.
        if qcontext.get('token'):
            return values

        missing = [label for key, label in REQUIRED_FIELDS.items() if not (qcontext.get(key) or '').strip()]
        if missing:
            raise UserError(_("الرجاء تعبئة الحقول المطلوبة: %s", "، ".join(missing)))
        if not qcontext.get('ibe_terms_accepted'):
            raise UserError(_("يجب الموافقة على الشروط والأحكام للمتابعة."))

        for key in EXTRA_TEXT_FIELDS:
            if qcontext.get(key):
                values[key] = qcontext[key].strip()
        for key, options in EXTRA_SELECTION_FIELDS.items():
            value = qcontext.get(key)
            if value:
                if value not in dict(options):
                    raise UserError(_("قيمة غير صالحة في الحقل: %s", key))
                values[key] = value
        for key in ('ibe_nationality_id', 'country_id'):
            if qcontext.get(key):
                try:
                    values[key] = int(qcontext[key])
                except ValueError:
                    raise UserError(_("قيمة غير صالحة في حقل الدولة."))
        if qcontext.get('ibe_experience_years'):
            try:
                values['ibe_experience_years'] = max(0, int(qcontext['ibe_experience_years']))
            except ValueError:
                raise UserError(_("سنوات الخبرة يجب أن تكون رقمًا."))
        if qcontext.get('ibe_birthdate'):
            if not re.match(r'^\d{4}-\d{2}-\d{2}$', qcontext['ibe_birthdate']):
                raise UserError(_("تاريخ الميلاد غير صالح."))
            values['ibe_birthdate'] = qcontext['ibe_birthdate']
        values['ibe_terms_accepted'] = True
        return values
