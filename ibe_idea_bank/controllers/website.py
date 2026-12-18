from odoo import http
from odoo.http import request


class IbeIdeaWebsite(http.Controller):

    @http.route('/ideas', type='http', auth='public', website=True, sitemap=True)
    def ideas_landing(self, **kw):
        Idea = request.env['ibe.idea'].sudo()
        values = {
            'total_ideas': Idea.search_count([]),
            'accepted_ideas': Idea.search_count([('stage_type', 'in', ('accepted', 'implementing', 'done'))]),
            'categories': request.env['ibe.idea.category'].sudo().search([]),
            'is_public': request.env.user._is_public(),
        }
        return request.render('ibe_idea_bank.ideas_landing', values)
