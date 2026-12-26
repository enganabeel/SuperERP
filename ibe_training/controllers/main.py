from odoo import fields, http
from odoo.exceptions import ValidationError
from odoo.http import request

from odoo.addons.portal.controllers.portal import CustomerPortal


class IbeTrainingPublic(http.Controller):

    def _published_domain(self):
        return [('website_published', '=', True), ('state', 'in', ('open', 'closed', 'done'))]

    @http.route('/trainings', type='http', auth='public', website=True, sitemap=True)
    def trainings(self, mode=None, **kw):
        Course = request.env['ibe.training.course'].sudo()
        domain = self._published_domain()
        if mode in ('in_person', 'online', 'hybrid'):
            domain.append(('mode', '=', mode))
        courses = Course.search(domain, order='state asc, date_start asc, id desc')
        my_regs = {}
        if not request.env.user._is_public():
            regs = request.env['ibe.training.registration'].sudo().search(
                [('partner_id', '=', request.env.user.partner_id.id), ('state', '!=', 'cancelled')])
            my_regs = {r.course_id.id: r for r in regs}
        return request.render('ibe_training.trainings_page', {
            'courses': courses, 'mode': mode, 'my_regs': my_regs})

    @http.route('/trainings/<int:course_id>', type='http', auth='public', website=True, sitemap=False)
    def training_detail(self, course_id, error=None, **kw):
        course = request.env['ibe.training.course'].sudo().browse(course_id).exists()
        if not course or not (course.website_published or request.env.user.has_group('ibe_training.group_ibe_training_user')):
            return request.not_found()
        reg = request.env['ibe.training.registration']
        if not request.env.user._is_public():
            reg = reg.sudo().search([('course_id', '=', course.id), ('state', '!=', 'cancelled'),
                                     ('partner_id', '=', request.env.user.partner_id.id)], limit=1)
        return request.render('ibe_training.training_detail_page', {
            'course': course, 'reg': reg, 'error': error})

    @http.route('/trainings/<int:course_id>/book', type='http', auth='user', website=True, methods=['POST'])
    def training_book(self, course_id, **kw):
        course = request.env['ibe.training.course'].sudo().browse(course_id).exists()
        if not course or not course.website_published:
            return request.not_found()
        partner = request.env.user.partner_id
        Reg = request.env['ibe.training.registration'].sudo()
        existing = Reg.search([('course_id', '=', course.id), ('partner_id', '=', partner.id)], limit=1)
        if existing and existing.state != 'cancelled':
            return request.redirect('/my/trainings/%s' % existing.id)
        if not course.can_book:
            return request.redirect('/trainings/%s?error=full' % course.id)
        try:
            if existing:  # حجز ملغى سابقًا: نعيد تفعيله
                existing.write({'state': 'pending', 'payment_state': 'unpaid' if course.price else 'free',
                                'price': course.price})
                if not course.price:
                    existing.action_confirm_free()
                reg = existing
            else:
                reg = Reg.create({'course_id': course.id, 'partner_id': partner.id, 'source': 'web'})
        except ValidationError:
            return request.redirect('/trainings/%s?error=full' % course.id)
        return request.redirect('/my/trainings/%s?new=1' % reg.id)

    @http.route('/certificate/verify', type='http', auth='public', website=True, sitemap=False)
    def certificate_verify_form(self, code=None, **kw):
        if code:
            return request.redirect('/certificate/verify/%s' % code.strip())
        return request.render('ibe_training.certificate_verify_page', {'cert': None, 'code': None})

    @http.route('/certificate/verify/<string:code>', type='http', auth='public', website=True, sitemap=False)
    def certificate_verify(self, code, **kw):
        cert = request.env['ibe.training.certificate'].sudo().search([('verify_code', '=', code.upper())], limit=1)
        return request.render('ibe_training.certificate_verify_page', {'cert': cert, 'code': code})


class IbeTrainingPortal(CustomerPortal):

    def _prepare_home_portal_values(self, counters):
        values = super()._prepare_home_portal_values(counters)
        partner = request.env.user.partner_id
        if 'training_count' in counters:
            values['training_count'] = request.env['ibe.training.registration'].sudo().search_count(
                [('partner_id', '=', partner.id), ('state', '!=', 'cancelled')])
        if 'certificate_count' in counters:
            values['certificate_count'] = request.env['ibe.training.certificate'].sudo().search_count(
                [('partner_id', '=', partner.id), ('state', '=', 'valid')])
        return values

    def _my_regs(self, state=None):
        domain = [('partner_id', '=', request.env.user.partner_id.id)]
        if state == 'active':
            domain.append(('state', '!=', 'cancelled'))
        return request.env['ibe.training.registration'].sudo().search(domain, order='id desc')

    @http.route('/my/trainings', type='http', auth='user', website=True)
    def my_trainings(self, **kw):
        regs = self._my_regs()
        active = regs.filtered(lambda r: r.state != 'cancelled')
        sessions = active.filtered(lambda r: r.state == 'confirmed').mapped('course_id.session_ids').filtered(
            lambda s: s.date_end >= fields.Datetime.now()).sorted('date_start')
        values = self._prepare_portal_layout_values()
        values.update({
            'regs': regs, 'page_name': 'trainings', 'upcoming': sessions[:6],
            'stats': {
                'total': len(active),
                'confirmed': len(active.filtered(lambda r: r.state == 'confirmed')),
                'pending': len(active.filtered(lambda r: r.state == 'pending')),
                'certs': len(regs.filtered(lambda r: r.certificate_id and r.certificate_id.state == 'valid')),
            },
        })
        return request.render('ibe_training.portal_my_trainings', values)

    @http.route('/my/trainings/<int:reg_id>', type='http', auth='user', website=True)
    def my_training(self, reg_id, new=None, **kw):
        reg = request.env['ibe.training.registration'].sudo().browse(reg_id).exists()
        if not reg or reg.partner_id != request.env.user.partner_id:
            return request.redirect('/my/trainings')
        att = {a.session_id.id: a.present for a in reg.attendance_ids}
        values = self._prepare_portal_layout_values()
        values.update({'reg': reg, 'course': reg.course_id, 'att': att, 'is_new': bool(new),
                       'page_name': 'trainings'})
        return request.render('ibe_training.portal_my_training', values)

    @http.route('/my/certificates', type='http', auth='user', website=True)
    def my_certificates(self, **kw):
        certs = request.env['ibe.training.certificate'].sudo().search(
            [('partner_id', '=', request.env.user.partner_id.id)], order='id desc')
        values = self._prepare_portal_layout_values()
        values.update({'certs': certs, 'page_name': 'certificates'})
        return request.render('ibe_training.portal_my_certificates', values)

    @http.route('/my/certificates/<int:cert_id>', type='http', auth='user', website=True)
    def my_certificate(self, cert_id, **kw):
        cert = request.env['ibe.training.certificate'].sudo().browse(cert_id).exists()
        user = request.env.user
        if not cert or not (cert.partner_id == user.partner_id
                            or user.has_group('ibe_training.group_ibe_training_user')):
            return request.redirect('/my/certificates')
        return request.render('ibe_training.certificate_print_page', {'cert': cert})
