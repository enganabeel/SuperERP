import base64

from odoo import _, http
from odoo.http import request

from odoo.addons.portal.controllers.portal import CustomerPortal, pager as portal_pager
from odoo.addons.ibe_idea_bank.models import const

MAX_FILE_SIZE = 10 * 1024 * 1024


class IbeIdeaPortal(CustomerPortal):

    def _idea_domain(self):
        return [('partner_id', '=', request.env.user.partner_id.id)]

    def _prepare_home_portal_values(self, counters):
        values = super()._prepare_home_portal_values(counters)
        if 'idea_count' in counters:
            Idea = request.env['ibe.idea']
            values['idea_count'] = Idea.search_count(self._idea_domain()) if Idea.has_access('read') else 0
        return values

    def _idea_form_values(self, **extra):
        env = request.env
        values = {
            'page_name': 'idea_new',
            'categories': env['ibe.idea.category'].sudo().search([]),
            'idea_fields': const.IDEA_FIELDS,
            'innovation_types': const.INNOVATION_TYPES,
            'maturity_levels': const.MATURITY_LEVELS,
            'ip_statuses': const.IP_STATUS,
            'form': {},
            'error': None,
        }
        values.update(extra)
        return values

    # ---- القائمة ---- #
    @http.route(['/my/ideas', '/my/ideas/page/<int:page>'], type='http', auth='user', website=True)
    def portal_my_ideas(self, page=1, sortby='date', **kw):
        Idea = request.env['ibe.idea']
        sortings = {
            'date': {'label': _("الأحدث"), 'order': 'id desc'},
            'name': {'label': _("العنوان"), 'order': 'name'},
            'stage': {'label': _("المرحلة"), 'order': 'stage_id, id desc'},
        }
        if sortby not in sortings:
            sortby = 'date'
        domain = self._idea_domain()
        total = Idea.search_count(domain)
        pager = portal_pager(url='/my/ideas', url_args={'sortby': sortby}, total=total, page=page,
                             step=self._items_per_page)
        ideas = Idea.search(domain, order=sortings[sortby]['order'], limit=self._items_per_page,
                            offset=pager['offset'])
        values = self._prepare_portal_layout_values()
        values.update({
            'ideas': ideas, 'pager': pager, 'sortings': sortings, 'sortby': sortby,
            'page_name': 'idea', 'default_url': '/my/ideas',
            'stage_counts': {s.name: Idea.search_count(domain + [('stage_id', '=', s.id)])
                             for s in request.env['ibe.idea.stage'].search([])},
        })
        return request.render('ibe_idea_bank.portal_my_ideas', values)

    # ---- التفاصيل ---- #
    @http.route('/my/ideas/<int:idea_id>', type='http', auth='user', website=True)
    def portal_my_idea(self, idea_id, submitted=None, **kw):
        idea = request.env['ibe.idea'].browse(idea_id)
        if not idea.exists() or not idea.has_access('read'):
            return request.redirect('/my/ideas')
        stages = request.env['ibe.idea.stage'].search([])
        steps = stages.filtered(lambda s: s.stage_type not in ('rejected', 'postponed', 'needs_info')
                                or s == idea.stage_id)
        attachments = request.env['ir.attachment'].sudo().search(
            [('res_model', '=', 'ibe.idea'), ('res_id', '=', idea.id)])
        for attachment in attachments:
            attachment.generate_access_token()
        values = self._prepare_portal_layout_values()
        values.update({
            'idea': idea, 'object': idea, 'steps': steps, 'attachments': attachments,
            'page_name': 'idea_detail', 'submitted': bool(submitted),
            'labels': {
                'idea_field': dict(const.IDEA_FIELDS), 'innovation_type': dict(const.INNOVATION_TYPES),
                'maturity': dict(const.MATURITY_LEVELS), 'ip_status': dict(const.IP_STATUS),
            },
            'token': idea.access_token,
        })
        return request.render('ibe_idea_bank.portal_my_idea', values)

    # ---- فكرة جديدة ---- #
    @http.route('/my/ideas/new', type='http', auth='user', website=True)
    def portal_idea_new(self, **kw):
        return request.render('ibe_idea_bank.portal_idea_new', self._idea_form_values())

    @http.route('/my/ideas/submit', type='http', auth='user', website=True, methods=['POST'])
    def portal_idea_submit(self, **post):
        required = {
            'name': "عنوان الفكرة", 'category_id': "التصنيف", 'idea_field': "المجال",
            'problem': "المشكلة / الفرصة", 'solution': "وصف الفكرة",
        }
        missing = [label for key, label in required.items() if not (post.get(key) or '').strip()]
        files = [f for f in request.httprequest.files.getlist('attachments') if f and f.filename]
        error = None
        if missing:
            error = _("الرجاء تعبئة الحقول المطلوبة: %s", "، ".join(missing))
        elif not post.get('accept_terms'):
            error = _("يجب الإقرار بأن الفكرة من إعدادك وأن البيانات صحيحة.")
        if error:
            return request.render('ibe_idea_bank.portal_idea_new', self._idea_form_values(form=post, error=error))

        def selection(key, options):
            return post.get(key) if post.get(key) in dict(options) else False

        def to_int(key):
            try:
                return max(0, int(post.get(key) or 0))
            except ValueError:
                return 0

        def to_float(key):
            try:
                return max(0.0, float(post.get(key) or 0))
            except ValueError:
                return 0.0

        partner = request.env.user.partner_id
        vals = {
            'name': post['name'].strip(),
            'partner_id': partner.id,
            'channel': 'portal',
            'category_id': int(post['category_id']) if post.get('category_id', '').isdigit() else False,
            'idea_field': selection('idea_field', const.IDEA_FIELDS),
            'innovation_type': selection('innovation_type', const.INNOVATION_TYPES),
            'maturity': selection('maturity', const.MATURITY_LEVELS),
            'ip_status': selection('ip_status', const.IP_STATUS) or 'none',
            'problem': post.get('problem'),
            'solution': post.get('solution'),
            'target_beneficiaries': post.get('target_beneficiaries'),
            'expected_impact': post.get('expected_impact'),
            'resources_needed': post.get('resources_needed'),
            'team_members': post.get('team_members'),
            'reference_links': post.get('reference_links'),
            'estimated_budget': to_float('estimated_budget'),
            'duration_months': to_int('duration_months'),
            'allow_sharing': bool(post.get('allow_sharing')),
        }
        idea = request.env['ibe.idea'].sudo().create(vals)
        for f in files:
            data = f.read()
            if len(data) > MAX_FILE_SIZE:
                continue
            request.env['ir.attachment'].sudo().create({
                'name': f.filename, 'datas': base64.b64encode(data),
                'res_model': 'ibe.idea', 'res_id': idea.id,
            })
        template = request.env.ref('ibe_idea_bank.mail_template_idea_received', raise_if_not_found=False)
        if template:
            idea.message_post_with_source(template, subtype_xmlid='mail.mt_comment')
        return request.redirect('/my/ideas/%s?submitted=1' % idea.id)
