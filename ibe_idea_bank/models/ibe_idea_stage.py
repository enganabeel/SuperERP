from odoo import api, fields, models

from . import const


class IbeIdeaStage(models.Model):
    _name = 'ibe.idea.stage'
    _description = "مرحلة الفكرة"
    _order = 'sequence, id'

    name = fields.Char(string="اسم المرحلة", required=True, translate=True)
    sequence = fields.Integer(string="الترتيب", default=10)
    stage_type = fields.Selection(const.STAGE_TYPES, string="نوع المرحلة", required=True, default='review',
                                  help="يُستخدم لتحديد سلوك الأزرار والتقارير وشكل المرحلة في البوابة.")
    fold = fields.Boolean(string="مطوية في الكانبان")
    description = fields.Text(string="وصف المرحلة (يظهر لصاحب الفكرة)", translate=True)
    badge_class = fields.Char(compute='_compute_badge_class')

    @api.depends('stage_type')
    def _compute_badge_class(self):
        mapping = {
            'new': 'text-bg-secondary', 'review': 'text-bg-info', 'evaluation': 'text-bg-primary',
            'needs_info': 'text-bg-warning', 'accepted': 'text-bg-success',
            'implementing': 'text-bg-success', 'done': 'text-bg-success',
            'rejected': 'text-bg-danger', 'postponed': 'text-bg-secondary',
        }
        for stage in self:
            stage.badge_class = mapping.get(stage.stage_type, 'text-bg-secondary')


class IbeIdeaCategory(models.Model):
    _name = 'ibe.idea.category'
    _description = "تصنيف الفكرة"
    _order = 'sequence, name'

    name = fields.Char(string="التصنيف", required=True, translate=True)
    sequence = fields.Integer(default=10)
    color = fields.Integer(string="اللون")


class IbeIdeaTag(models.Model):
    _name = 'ibe.idea.tag'
    _description = "وسم الفكرة"

    name = fields.Char(string="الوسم", required=True, translate=True)
    color = fields.Integer(string="اللون")

    _sql_constraints = [('name_uniq', 'unique (name)', "هذا الوسم موجود مسبقًا.")]
