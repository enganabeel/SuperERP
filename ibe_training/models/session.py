from odoo import _, api, fields, models


class IbeTrainingSession(models.Model):
    _name = 'ibe.training.session'
    _description = "جلسة تدريبية"
    _order = 'date_start, id'

    name = fields.Char(string="عنوان الجلسة", required=True, translate=True)
    course_id = fields.Many2one('ibe.training.course', string="الدورة", required=True, ondelete='cascade', index=True)
    date_start = fields.Datetime(string="تبدأ", required=True)
    date_end = fields.Datetime(string="تنتهي", required=True)
    venue = fields.Char(string="المكان", help="اتركه فارغًا لاستخدام مكان الدورة.")
    online_url = fields.Char(string="رابط الجلسة", help="اتركه فارغًا لاستخدام رابط الدورة.")
    instructor = fields.Char(string="المدرّب")
    notes = fields.Text(string="ملاحظات")
    attendance_ids = fields.One2many('ibe.training.attendance', 'session_id', string="الحضور")
    present_count = fields.Integer(compute='_compute_present')
    display_venue = fields.Char(compute='_compute_display')
    display_url = fields.Char(compute='_compute_display')

    _sql_constraints = [('dates_check', 'CHECK(date_end >= date_start)', "تاريخ نهاية الجلسة يجب أن يكون بعد بدايتها.")]

    @api.depends('venue', 'online_url', 'course_id.venue', 'course_id.online_url')
    def _compute_display(self):
        for s in self:
            s.display_venue = s.venue or s.course_id.venue or ''
            s.display_url = s.online_url or s.course_id.online_url or ''

    @api.depends('attendance_ids.present')
    def _compute_present(self):
        for s in self:
            s.present_count = len(s.attendance_ids.filtered('present'))

    def action_load_registrations(self):
        """ينشئ سطر حضور لكل مسجَّل مؤكد."""
        Att = self.env['ibe.training.attendance']
        for s in self:
            existing = s.attendance_ids.mapped('registration_id')
            for reg in s.course_id.registration_ids.filtered(lambda r: r.state == 'confirmed') - existing:
                Att.create({'session_id': s.id, 'registration_id': reg.id})
        return True

    def action_mark_all_present(self):
        self.mapped('attendance_ids').write({'present': True})


class IbeTrainingAttendance(models.Model):
    _name = 'ibe.training.attendance'
    _description = "حضور جلسة"
    _order = 'session_id, partner_id'

    session_id = fields.Many2one('ibe.training.session', required=True, ondelete='cascade', index=True, string="الجلسة")
    registration_id = fields.Many2one('ibe.training.registration', required=True, ondelete='cascade', index=True,
                                      string="التسجيل")
    partner_id = fields.Many2one(related='registration_id.partner_id', store=True, string="المتدرب")
    course_id = fields.Many2one(related='session_id.course_id', store=True)
    present = fields.Boolean(string="حاضر")

    _sql_constraints = [('uniq', 'unique(session_id, registration_id)', "تم تسجيل حضور هذا المتدرب لهذه الجلسة مسبقًا.")]
