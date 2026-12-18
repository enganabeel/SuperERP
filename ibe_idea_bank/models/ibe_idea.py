from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

from . import const


class IbeIdea(models.Model):
    _name = 'ibe.idea'
    _description = "فكرة ابتكارية"
    _inherit = ['portal.mixin', 'mail.thread', 'mail.activity.mixin']
    _order = 'priority desc, id desc'
    _mail_post_access = 'read'

    # === الأساسيات === #
    name = fields.Char(string="عنوان الفكرة", required=True, tracking=True)
    code = fields.Char(string="رقم الفكرة", readonly=True, copy=False, default='/')
    active = fields.Boolean(default=True)
    company_id = fields.Many2one('res.company', string="الشركة", default=lambda self: self.env.company)
    currency_id = fields.Many2one(related='company_id.currency_id')
    color = fields.Integer(string="اللون")
    priority = fields.Selection(
        [('0', "عادية"), ('1', "متوسطة"), ('2', "عالية"), ('3', "عاجلة")],
        string="الأولوية", default='0')
    submission_date = fields.Datetime(string="تاريخ التقديم", default=fields.Datetime.now, readonly=True)
    channel = fields.Selection([('portal', "البوابة"), ('internal', "داخلي")], string="قناة التقديم", default='internal')

    # === صاحب الفكرة === #
    partner_id = fields.Many2one('res.partner', string="صاحب الفكرة", required=True, tracking=True, index=True)
    partner_email = fields.Char(related='partner_id.email', string="البريد الإلكتروني")
    partner_phone = fields.Char(related='partner_id.phone', string="الهاتف")
    partner_member_type = fields.Selection(related='partner_id.ibe_member_type', string="صفة المبتكر")
    partner_organization = fields.Char(related='partner_id.ibe_organization', string="الجهة")
    team_members = fields.Text(string="أعضاء الفريق")

    # === المرحلة والمتابعة === #
    stage_id = fields.Many2one(
        'ibe.idea.stage', string="المرحلة", tracking=True, index=True, copy=False,
        group_expand='_read_group_stage_ids',
        default=lambda self: self.env['ibe.idea.stage'].search([], limit=1))
    stage_type = fields.Selection(related='stage_id.stage_type', string="نوع المرحلة")
    kanban_state = fields.Selection(
        [('normal', "قيد العمل"), ('done', "جاهزة"), ('blocked', "معلّقة")],
        string="حالة المتابعة", default='normal', tracking=True)
    user_id = fields.Many2one(
        'res.users', string="المراجع المسؤول", tracking=True, domain=[('share', '=', False)])
    deadline = fields.Date(string="موعد إنهاء المراجعة", tracking=True)

    # === تفاصيل الفكرة === #
    category_id = fields.Many2one('ibe.idea.category', string="التصنيف", tracking=True)
    tag_ids = fields.Many2many('ibe.idea.tag', string="الوسوم")
    idea_field = fields.Selection(const.IDEA_FIELDS, string="المجال")
    innovation_type = fields.Selection(const.INNOVATION_TYPES, string="نوع الابتكار")
    maturity = fields.Selection(const.MATURITY_LEVELS, string="مستوى النضج")
    problem = fields.Text(string="المشكلة / الفرصة")
    solution = fields.Text(string="وصف الفكرة والحل المقترح")
    target_beneficiaries = fields.Text(string="الفئة المستفيدة")
    expected_impact = fields.Text(string="الأثر المتوقع")
    resources_needed = fields.Text(string="الموارد والدعم المطلوب")
    estimated_budget = fields.Monetary(string="الميزانية التقديرية", currency_field='currency_id')
    duration_months = fields.Integer(string="المدة المتوقعة (بالأشهر)")
    ip_status = fields.Selection(const.IP_STATUS, string="الملكية الفكرية", default='none')
    reference_links = fields.Char(string="روابط مرجعية")
    allow_sharing = fields.Boolean(string="السماح بمشاركة الفكرة مع الشركاء والمستثمرين")

    # === التقييم الداخلي === #
    score_novelty = fields.Integer(string="الجدّة (0-5)", tracking=True)
    score_feasibility = fields.Integer(string="قابلية التنفيذ (0-5)", tracking=True)
    score_impact = fields.Integer(string="الأثر (0-5)", tracking=True)
    score_alignment = fields.Integer(string="الملاءمة لأهداف الجمعية (0-5)", tracking=True)
    total_score = fields.Float(string="الدرجة (%)", compute='_compute_total_score', store=True)
    evaluation_notes = fields.Html(string="ملاحظات التقييم الداخلية")
    portal_feedback = fields.Text(string="ملاحظات للمبتكر (تظهر في البوابة)", tracking=True)

    attachment_count = fields.Integer(compute='_compute_attachment_count', string="المرفقات")

    # === الحسابات === #
    @api.depends('score_novelty', 'score_feasibility', 'score_impact', 'score_alignment')
    def _compute_total_score(self):
        for idea in self:
            total = idea.score_novelty + idea.score_feasibility + idea.score_impact + idea.score_alignment
            idea.total_score = total / 20.0 * 100.0

    def _compute_attachment_count(self):
        data = self.env['ir.attachment']._read_group(
            [('res_model', '=', 'ibe.idea'), ('res_id', 'in', self.ids)], ['res_id'], ['__count'])
        mapped = dict(data)
        for idea in self:
            idea.attachment_count = mapped.get(idea.id, 0)

    def _compute_access_url(self):
        super()._compute_access_url()
        for idea in self:
            idea.access_url = '/my/ideas/%s' % idea.id

    @api.constrains('score_novelty', 'score_feasibility', 'score_impact', 'score_alignment')
    def _check_scores(self):
        for idea in self:
            for value in (idea.score_novelty, idea.score_feasibility, idea.score_impact, idea.score_alignment):
                if value < 0 or value > 5:
                    raise ValidationError(_("درجات التقييم يجب أن تكون بين 0 و 5."))

    @api.model
    def _read_group_stage_ids(self, stages, domain, order=None):
        return stages.search([], order=stages._order)

    # === ORM === #
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('code') or vals.get('code') == '/':
                vals['code'] = self.env['ir.sequence'].next_by_code('ibe.idea') or '/'
        ideas = super().create(vals_list)
        for idea in ideas:
            if idea.partner_id:
                idea.message_subscribe(partner_ids=idea.partner_id.ids)
        return ideas

    def _track_subtype(self, init_values):
        self.ensure_one()
        if 'stage_id' in init_values:
            return self.env.ref('ibe_idea_bank.mt_idea_stage')
        return super()._track_subtype(init_values)

    # === الإجراءات === #
    def _move_to(self, stage_type):
        stage = self.env['ibe.idea.stage'].search([('stage_type', '=', stage_type)], limit=1)
        if not stage:
            raise ValidationError(_("لا توجد مرحلة من هذا النوع. أضفها من التهيئة."))
        self.write({'stage_id': stage.id, 'kanban_state': 'normal'})

    def action_start_review(self):
        self._move_to('review')

    def action_start_evaluation(self):
        self._move_to('evaluation')

    def action_needs_info(self):
        self._move_to('needs_info')

    def action_accept(self):
        self._move_to('accepted')

    def action_implement(self):
        self._move_to('implementing')

    def action_done(self):
        self._move_to('done')

    def action_postpone(self):
        self._move_to('postponed')

    def action_reject(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': _("رفض الفكرة"),
            'res_model': 'ibe.idea.reject.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_idea_id': self.id},
        }

    def action_contact_owner(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': _("مراسلة صاحب الفكرة"),
            'res_model': 'mail.compose.message',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_model': 'ibe.idea',
                'default_res_ids': self.ids,
                'default_partner_ids': self.partner_id.ids,
                'default_composition_mode': 'comment',
                'default_subtype_xmlid': 'mail.mt_comment',
            },
        }

    def action_view_attachments(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': _("المرفقات"),
            'res_model': 'ir.attachment',
            'view_mode': 'kanban,list,form',
            'domain': [('res_model', '=', 'ibe.idea'), ('res_id', '=', self.id)],
            'context': {'default_res_model': 'ibe.idea', 'default_res_id': self.id},
        }
