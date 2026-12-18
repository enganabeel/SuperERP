from odoo import api, fields, models

from . import const


class ResPartner(models.Model):
    _inherit = 'res.partner'

    ibe_member_type = fields.Selection(const.MEMBER_TYPES, string="صفة المبتكر")
    ibe_gender = fields.Selection(const.GENDERS, string="الجنس")
    ibe_birthdate = fields.Date(string="تاريخ الميلاد")
    ibe_nationality_id = fields.Many2one('res.country', string="الجنسية")
    ibe_organization = fields.Char(string="الجهة / الجامعة / الشركة")
    ibe_job_title = fields.Char(string="المسمى الوظيفي / المرحلة الدراسية")
    ibe_education_level = fields.Selection(const.EDUCATION_LEVELS, string="المؤهل العلمي")
    ibe_specialization = fields.Char(string="التخصص")
    ibe_experience_years = fields.Integer(string="سنوات الخبرة")
    ibe_linkedin = fields.Char(string="رابط لينكدإن / الملف المهني")
    ibe_interests = fields.Text(string="مجالات الاهتمام")
    ibe_bio = fields.Text(string="نبذة تعريفية")
    ibe_source = fields.Selection(const.SOURCES, string="كيف عرفت بالجمعية؟")
    ibe_terms_accepted = fields.Boolean(string="وافق على الشروط والأحكام")
    ibe_idea_count = fields.Integer(string="عدد الأفكار", compute='_compute_ibe_idea_count')

    def _compute_ibe_idea_count(self):
        data = self.env['ibe.idea'].sudo()._read_group(
            [('partner_id', 'in', self.ids)], ['partner_id'], ['__count'])
        mapped = {partner.id: count for partner, count in data}
        for partner in self:
            partner.ibe_idea_count = mapped.get(partner.id, 0)
