from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError


class IbeTrainingRegistration(models.Model):
    _name = 'ibe.training.registration'
    _description = "تسجيل في دورة"
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'id desc'

    name = fields.Char(string="رقم التسجيل", readonly=True, copy=False, default='/')
    course_id = fields.Many2one('ibe.training.course', string="الدورة", required=True, ondelete='restrict',
                                index=True, tracking=True)
    partner_id = fields.Many2one('res.partner', string="المتدرب", required=True, index=True, tracking=True)
    email = fields.Char(related='partner_id.email', string="البريد", readonly=True)
    phone = fields.Char(related='partner_id.phone', string="الجوال", readonly=True)
    state = fields.Selection([('pending', "بانتظار السداد"), ('confirmed', "مؤكد"), ('cancelled', "ملغى")],
                             string="الحالة", default='pending', tracking=True, required=True)
    source = fields.Selection([('web', "الموقع"), ('manual', "يدوي")], string="المصدر", default='manual')
    currency_id = fields.Many2one(related='course_id.currency_id')
    price = fields.Monetary(string="السعر", currency_field='currency_id')
    payment_state = fields.Selection([('unpaid', "غير مسدد"), ('paid', "مسدد"), ('free', "مجانية")],
                                     string="السداد", default='unpaid', tracking=True)
    payment_method = fields.Selection([('bank', "تحويل بنكي"), ('cash', "نقدًا"), ('card', "بطاقة / نقطة بيع"),
                                       ('other', "أخرى")], string="طريقة السداد")
    payment_ref = fields.Char(string="مرجع الحوالة / الإيصال")
    payment_date = fields.Date(string="تاريخ السداد")
    paid_amount = fields.Monetary(string="المبلغ المسدد", currency_field='currency_id')
    payment_note = fields.Text(string="ملاحظات السداد")
    attendance_ids = fields.One2many('ibe.training.attendance', 'registration_id', string="الحضور")
    attendance_rate = fields.Float(string="نسبة الحضور (%)", compute='_compute_attendance')
    attended_count = fields.Integer(string="الجلسات الحاضرة", compute='_compute_attendance')
    certificate_id = fields.Many2one('ibe.training.certificate', string="الشهادة", readonly=True, copy=False)
    next_session_id = fields.Many2one('ibe.training.session', compute='_compute_next_session')
    payment_info = fields.Text(compute='_compute_payment_info')

    _sql_constraints = [('partner_course_uniq', 'unique(course_id, partner_id)',
                         "هذا المتدرب مسجَّل في الدورة مسبقًا.")]

    @api.depends('attendance_ids.present', 'course_id.session_ids')
    def _compute_attendance(self):
        for r in self:
            total = len(r.course_id.session_ids)
            present = len(r.attendance_ids.filtered('present'))
            r.attended_count = present
            r.attendance_rate = (present * 100.0 / total) if total else 0.0

    @api.depends('course_id.session_ids.date_end')
    def _compute_next_session(self):
        now = fields.Datetime.now()
        for r in self:
            up = r.course_id.session_ids.filtered(lambda s: s.date_end >= now).sorted('date_start')
            r.next_session_id = up[:1]

    @api.depends('course_id.payment_instructions')
    def _compute_payment_info(self):
        for r in self:
            r.payment_info = r.course_id.get_payment_info()

    @api.constrains('course_id', 'state')
    def _check_seats(self):
        for r in self:
            c = r.course_id
            if r.state != 'cancelled' and c.seats_max and c.seats_taken > c.seats_max:
                raise ValidationError(_("اكتملت مقاعد الدورة «%s».") % c.name)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', '/') == '/':
                vals['name'] = self.env['ir.sequence'].next_by_code('ibe.training.registration') or '/'
            course = self.env['ibe.training.course'].browse(vals.get('course_id'))
            if course and 'price' not in vals:
                vals['price'] = course.price
            if course and not course.price and not vals.get('payment_state'):
                vals['payment_state'] = 'free'
                vals.setdefault('state', 'confirmed')
        return super().create(vals_list)

    def action_confirm_payment(self):
        for r in self:
            vals = {'state': 'confirmed', 'payment_state': 'paid' if r.price else 'free'}
            if not r.payment_date:
                vals['payment_date'] = fields.Date.context_today(r)
            if not r.paid_amount:
                vals['paid_amount'] = r.price
            r.write(vals)
            r.message_post(body=_("تم تأكيد السداد والتسجيل."))

    def action_confirm_free(self):
        self.write({'state': 'confirmed'})

    def action_cancel(self):
        self.write({'state': 'cancelled'})

    def action_reset(self):
        self.write({'state': 'pending'})

    def _issue_certificate(self):
        self.ensure_one()
        if self.certificate_id:
            return self.certificate_id
        cert = self.env['ibe.training.certificate'].create({'registration_id': self.id})
        self.certificate_id = cert
        return cert

    def action_issue_certificate(self):
        for r in self:
            if r.state != 'confirmed':
                raise UserError(_("لا تُصدر الشهادة إلا لتسجيل مؤكد."))
            r._issue_certificate()
        return True

    def action_view_certificate(self):
        self.ensure_one()
        return {'type': 'ir.actions.act_window', 'res_model': 'ibe.training.certificate',
                'res_id': self.certificate_id.id, 'view_mode': 'form'}

    def action_load_attendance(self):
        for r in self:
            for s in r.course_id.session_ids - r.attendance_ids.mapped('session_id'):
                self.env['ibe.training.attendance'].create({'session_id': s.id, 'registration_id': r.id})
