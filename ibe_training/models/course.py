from odoo import _, api, fields, models
from odoo.exceptions import UserError


class IbeTrainingCourse(models.Model):
    _name = 'ibe.training.course'
    _description = "دورة حضورية"
    _inherit = ['mail.thread', 'mail.activity.mixin', 'website.published.mixin']
    _order = 'date_start desc, id desc'

    name = fields.Char(string="اسم الدورة", required=True, translate=True, tracking=True)
    code = fields.Char(string="الرمز", readonly=True, copy=False, default='/')
    state = fields.Selection([
        ('draft', "مسودة"), ('open', "التسجيل مفتوح"), ('closed', "التسجيل مغلق"),
        ('done', "منتهية"), ('cancel', "ملغاة")], string="الحالة", default='draft', tracking=True, required=True)
    mode = fields.Selection([('in_person', "حضورية"), ('online', "عن بُعد (أونلاين)"), ('hybrid', "مدمجة")],
                            string="نمط الدورة", default='in_person', required=True)
    subtitle = fields.Char(string="وصف مختصر", translate=True)
    description = fields.Html(string="وصف الدورة", translate=True, sanitize=True)
    objectives = fields.Html(string="أهداف الدورة", translate=True, sanitize=True)
    instructor = fields.Char(string="المدرّب", tracking=True)
    venue = fields.Char(string="مكان الانعقاد", translate=True)
    online_url = fields.Char(string="رابط الجلسات الأونلاين", help="يظهر للمسجَّل بعد تأكيد السداد.")
    image = fields.Image(string="صورة الدورة", max_width=1280, max_height=720)
    price = fields.Monetary(string="سعر الدورة", currency_field='currency_id', tracking=True)
    currency_id = fields.Many2one('res.currency', default=lambda s: s.env.company.currency_id, required=True)
    seats_max = fields.Integer(string="عدد المقاعد", default=20, tracking=True)
    seats_taken = fields.Integer(string="المقاعد المحجوزة", compute='_compute_seats')
    seats_available = fields.Integer(string="المقاعد المتاحة", compute='_compute_seats')
    cert_hours = fields.Float(string="ساعات الشهادة", default=8.0)
    certificate_enabled = fields.Boolean(string="تمنح شهادة", default=True)
    min_attendance = fields.Float(string="الحد الأدنى للحضور (%)",
                                  default=lambda s: s.env.company.ibe_training_min_attendance or 75.0)
    payment_instructions = fields.Text(string="بيانات السداد (خاصة بهذه الدورة)",
                                       help="اتركها فارغة لاستخدام بيانات السداد العامة من إعدادات الشركة.")
    session_ids = fields.One2many('ibe.training.session', 'course_id', string="الجلسات")
    registration_ids = fields.One2many('ibe.training.registration', 'course_id', string="التسجيلات")
    certificate_ids = fields.One2many('ibe.training.certificate', 'course_id', string="الشهادات")
    date_start = fields.Datetime(string="تبدأ", compute='_compute_dates', store=True)
    date_end = fields.Datetime(string="تنتهي", compute='_compute_dates', store=True)
    session_count = fields.Integer(compute='_compute_counts')
    registration_count = fields.Integer(compute='_compute_counts')
    certificate_count = fields.Integer(compute='_compute_counts')
    can_book = fields.Boolean(compute='_compute_seats')
    paid_total = fields.Monetary(string="المحصَّل", currency_field='currency_id', compute='_compute_counts')

    @api.depends('session_ids.date_start', 'session_ids.date_end')
    def _compute_dates(self):
        for c in self:
            starts = c.session_ids.mapped('date_start')
            ends = c.session_ids.mapped('date_end')
            c.date_start = min(starts) if starts else False
            c.date_end = max(ends) if ends else False

    @api.depends('seats_max', 'registration_ids.state', 'state')
    def _compute_seats(self):
        for c in self:
            taken = len(c.registration_ids.filtered(lambda r: r.state != 'cancelled'))
            c.seats_taken = taken
            c.seats_available = max(c.seats_max - taken, 0) if c.seats_max else 0
            c.can_book = c.state == 'open' and (not c.seats_max or taken < c.seats_max)

    def _compute_counts(self):
        for c in self:
            c.session_count = len(c.session_ids)
            c.registration_count = len(c.registration_ids.filtered(lambda r: r.state != 'cancelled'))
            c.certificate_count = len(c.certificate_ids)
            c.paid_total = sum(c.registration_ids.filtered(lambda r: r.payment_state == 'paid').mapped('paid_amount'))

    def _compute_website_url(self):
        super()._compute_website_url()
        for c in self:
            c.website_url = '/trainings/%s' % c.id

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('code', '/') == '/':
                vals['code'] = self.env['ir.sequence'].next_by_code('ibe.training.course') or '/'
        return super().create(vals_list)

    def get_payment_info(self):
        self.ensure_one()
        return self.payment_instructions or self.env.company.sudo().ibe_training_payment_info or ''

    def action_open(self):
        for c in self:
            if not c.session_ids:
                raise UserError(_("أضف جلسة واحدة على الأقل قبل فتح التسجيل."))
        self.write({'state': 'open', 'website_published': True})

    def action_close(self):
        self.write({'state': 'closed'})

    def action_done(self):
        self.write({'state': 'done'})

    def action_cancel(self):
        self.write({'state': 'cancel', 'website_published': False})

    def action_draft(self):
        self.write({'state': 'draft'})

    def action_issue_certificates(self):
        count = 0
        for c in self:
            for reg in c.registration_ids.filtered(
                    lambda r: r.state == 'confirmed' and not r.certificate_id and r.attendance_rate >= c.min_attendance):
                reg._issue_certificate()
                count += 1
        return {'type': 'ir.actions.client', 'tag': 'display_notification', 'params': {
            'title': _("الشهادات"), 'message': _("تم إصدار %s شهادة.") % count, 'type': 'success'}}

    def _action_list(self, model, name, extra_ctx=None):
        self.ensure_one()
        ctx = {'default_course_id': self.id}
        ctx.update(extra_ctx or {})
        return {'type': 'ir.actions.act_window', 'name': name, 'res_model': model, 'view_mode': 'list,form',
                'domain': [('course_id', '=', self.id)], 'context': ctx}

    def action_view_sessions(self):
        return self._action_list('ibe.training.session', _("الجلسات"))

    def action_view_registrations(self):
        return self._action_list('ibe.training.registration', _("التسجيلات"))

    def action_view_certificates(self):
        return self._action_list('ibe.training.certificate', _("الشهادات"))
