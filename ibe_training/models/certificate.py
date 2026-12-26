import secrets

from odoo import api, fields, models


class IbeTrainingCertificate(models.Model):
    _name = 'ibe.training.certificate'
    _description = "شهادة دورة"
    _inherit = ['mail.thread']
    _order = 'id desc'

    name = fields.Char(string="رقم الشهادة", readonly=True, copy=False, default='/')
    registration_id = fields.Many2one('ibe.training.registration', string="التسجيل", required=True,
                                      ondelete='cascade', index=True)
    partner_id = fields.Many2one(related='registration_id.partner_id', store=True, string="المتدرب")
    course_id = fields.Many2one(related='registration_id.course_id', store=True, string="الدورة")
    issue_date = fields.Date(string="تاريخ الإصدار", default=fields.Date.context_today, required=True)
    hours = fields.Float(string="الساعات")
    verify_code = fields.Char(string="رمز التحقق", readonly=True, copy=False, index=True)
    state = fields.Selection([('valid', "سارية"), ('revoked', "ملغاة")], string="الحالة", default='valid',
                             tracking=True)
    verify_url = fields.Char(compute='_compute_urls')
    portal_url = fields.Char(compute='_compute_urls')

    _sql_constraints = [('reg_uniq', 'unique(registration_id)', "لهذا التسجيل شهادة مسبقًا.")]

    @api.depends('verify_code')
    def _compute_urls(self):
        base = self.env['ir.config_parameter'].sudo().get_param('web.base.url', '')
        for c in self:
            c.verify_url = '%s/certificate/verify/%s' % (base, c.verify_code or '')
            c.portal_url = '/my/certificates/%s' % c.id

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', '/') == '/':
                vals['name'] = self.env['ir.sequence'].next_by_code('ibe.training.certificate') or '/'
            vals.setdefault('verify_code', secrets.token_hex(6).upper())
            if not vals.get('hours') and vals.get('registration_id'):
                reg = self.env['ibe.training.registration'].browse(vals['registration_id'])
                vals['hours'] = reg.course_id.cert_hours
        return super().create(vals_list)

    def action_revoke(self):
        self.write({'state': 'revoked'})

    def action_restore(self):
        self.write({'state': 'valid'})

    def action_preview(self):
        self.ensure_one()
        return {'type': 'ir.actions.act_url', 'url': '/my/certificates/%s' % self.id, 'target': 'new'}
