# -*- coding: utf-8 -*-
from markupsafe import Markup, escape

from odoo import _, api, fields, models, tools

from .ea_base import CHANGE_TYPE_SELECTION, STATE_SELECTION
from .ea_constants import ENTITY_MODELS

PALETTE = ['#1f77b4', '#2ca02c', '#ff7f0e', '#9467bd', '#17becf', '#d62728', '#8c564b', '#7f7f7f']


class EaEntityReport(models.Model):
    """Read-only union of every architecture element (landscape reporting)."""
    _name = 'ea.entity.report'
    _description = 'Enterprise Architecture Landscape'
    _auto = False
    _order = 'layer_id, component_id, ref'

    res_model = fields.Char(string='Model', readonly=True)
    res_id = fields.Integer(string='Record ID', readonly=True)
    name = fields.Char(string='Name', readonly=True)
    ref = fields.Char(string='Reference', readonly=True)
    state = fields.Selection(STATE_SELECTION, string='State', readonly=True)
    change_type = fields.Selection(CHANGE_TYPE_SELECTION, string='Change Type', readonly=True)
    layer_id = fields.Many2one('ea.layer', string='Layer', readonly=True)
    component_id = fields.Many2one('ea.component', string='Component', readonly=True)
    type_id = fields.Many2one('ea.entity.type', string='Entity Type', readonly=True)
    transition_id = fields.Many2one('ea.transition', string='Transition', readonly=True)
    active = fields.Boolean(string='Active', readonly=True)
    create_date = fields.Datetime(string='Created on', readonly=True)
    entity_count = fields.Integer(string='Elements', readonly=True)

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        selects = []
        for idx, model in enumerate(ENTITY_MODELS, 1):
            table = model.replace('.', '_')
            selects.append(
                "SELECT t.id * 100 + %d AS id, '%s' AS res_model, t.id AS res_id, t.name, t.ref, t.state, "
                "t.change_type, t.layer_id, t.component_id, t.type_id, t.transition_id, t.active, "
                "t.create_date, 1 AS entity_count FROM %s t WHERE t.active IS NOT FALSE"
                % (idx, model, table))
        self.env.cr.execute('CREATE OR REPLACE VIEW %s AS (%s)' % (self._table, ' UNION ALL '.join(selects)))

    @api.model
    def _flush_search(self, domain, fields=None, order=None, seen=None):
        # the view reads many tables: make sure pending writes reach the database first
        self.env.flush_all()
        return super()._flush_search(domain, fields=fields, order=order, seen=seen)

    def action_open_record(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'res_model': self.res_model,
            'res_id': self.res_id,
            'view_mode': 'form',
        }


class EaLayerGraphWizard(models.TransientModel):
    """Layered picture of the whole reference model (layers > components with element counts)."""
    _name = 'ea.layer.graph.wizard'
    _description = 'Enterprise Architecture Model Diagram'

    mode = fields.Selection([('model', 'Model'), ('integrated', 'Integrated')], default='model')
    diagram_html = fields.Html(string='Diagram', compute='_compute_diagram_html', sanitize=False)

    @api.depends('mode')
    def _compute_diagram_html(self):
        for wiz in self:
            wiz.diagram_html = wiz._build_diagram()

    def _build_diagram(self):
        self.ensure_one()
        parts = [Markup('<div style="padding:8px">')]
        layers = self.env['ea.layer'].search([])
        for layer in layers:
            comps = layer.component_ids.sorted(lambda c: (c.sequence, c.id))
            if not comps:
                continue
            boxes = []
            for comp in comps:
                model = comp.data_model_name
                count = 0
                if model and model in self.env:
                    count = self.env[model].search_count([])
                boxes.append(Markup(
                    '<div style="display:inline-block;min-width:150px;margin:4px;padding:8px 12px;text-align:center;'
                    'border-radius:6px;background:%s;color:%s;border:1px solid rgba(0,0,0,.15)">'
                    '<div style="font-weight:600">%s</div><div style="font-size:12px">%s</div></div>')
                    % (escape(comp.background_color or '#337ab7'), escape(comp.font_color or '#fff'),
                       escape(comp.name), count))
            parts.append(Markup(
                '<div style="display:flex;align-items:stretch;margin-bottom:10px;border:1px solid #ccd;'
                'border-radius:8px;overflow:hidden"><div style="flex:0 0 150px;display:flex;align-items:center;'
                'justify-content:center;font-weight:bold;background:%s;color:%s;padding:8px;text-align:center">%s</div>'
                '<div style="flex:1;padding:6px;background:#fafafa">%s</div></div>')
                % (escape(layer.background_color or '#66c2ff'), escape(layer.font_color or '#141414'),
                   escape(layer.name), Markup('').join(boxes)))
        if self.mode == 'integrated':
            rows = []
            for rel in self.env['ea.component.relation'].search([]):
                rows.append(Markup('<tr><td>%s</td><td style="text-align:center">%s &rarr;</td><td>%s</td></tr>')
                            % (escape(rel.source_type.name), escape(rel.name), escape(rel.dest_type.name)))
            parts.append(Markup(
                '<h4 style="margin-top:18px">%s</h4><table class="table table-sm table-striped">'
                '<thead><tr><th>%s</th><th>%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table>')
                % (_('Component relations'), _('Source Component'), _('Relation'), _('Destination Component'),
                   Markup('').join(rows)))
        parts.append(Markup('</div>'))
        return Markup('').join(parts)


class EaDashboard(models.AbstractModel):
    _name = 'ea.dashboard'
    _description = 'Enterprise Architecture Dashboard'

    @api.model
    def get_data(self):
        env = self.env
        env.flush_all()

        def count(model, domain=None):
            return env[model].search_count(domain or [])

        def pct(part, total):
            return round(part * 100.0 / total) if total else 0

        kpi_defs = [
            (_('Business Services'), 'ea.entity.business.service', '#2e8b57'),
            (_('Applications'), 'ea.entity.application', '#2f3b52'),
            (_('Technology Services'), 'ea.entity.technology.service', '#6b7f6b'),
            (_('Work Packages'), 'ea.entity.work.package', '#6f5fa8'),
            (_('Business Capabilities'), 'ea.entity.business.capability', '#3b3f8f'),
            (_('Gaps'), 'ea.entity.gap', '#b5651d'),
        ]
        kpis = [{'label': str(label), 'value': count(model), 'model': model, 'color': color}
                for label, model, color in kpi_defs]

        apps = count('ea.entity.application')
        app_comps = count('ea.entity.application.component')
        gauges = [
            {'label': str(_('Applications linked to business capabilities')),
             'value': pct(count('ea.entity.application', [('service_ids.business_capability_ids', '!=', False)]), apps)},
            {'label': str(_('Application components data completeness')),
             'value': pct(count('ea.entity.application.component', [('purpose', '!=', False)]), app_comps)},
            {'label': str(_('Applications linked to services')),
             'value': pct(count('ea.entity.application', [('service_ids', '!=', False)]), apps)},
        ]

        def grouped(model, field, domain=None):
            rows = env[model]._read_group(domain or [], groupby=[field], aggregates=['__count'])
            out = []
            for rec, cnt in rows:
                out.append({'label': rec.display_name if rec else str(env._('Undefined')), 'count': cnt})
            return out

        def with_pct(rows):
            top = max([r['count'] for r in rows] or [1])
            for i, r in enumerate(rows):
                r['pct'] = pct(r['count'], top)
                r['color'] = PALETTE[i % len(PALETTE)]
            return rows

        layers = with_pct(grouped('ea.entity.report', 'layer_id'))
        total = sum(r['count'] for r in layers) or 1
        for r in layers:
            r['share'] = round(r['count'] * 100.0 / total, 1)
        gaps = with_pct(grouped('ea.entity.gap', 'affected_type_id'))
        goals = with_pct(grouped('ea.entity.ea.objective', 'strategic_goal_id'))
        status_labels = dict(env['ea.entity.project']._fields['project_status']._description_selection(env))
        projects = []
        for status, cnt in env['ea.entity.project']._read_group([], groupby=['project_status'], aggregates=['__count']):
            projects.append({'label': status_labels.get(status, str(env._('Undefined'))), 'count': cnt})
        projects = with_pct(projects)
        return {
            'kpis': kpis,
            'gauges': gauges,
            'layers': layers,
            'gaps': gaps,
            'goals': goals,
            'projects': projects,
            'titles': {
                'layers': str(_('Elements per layer')),
                'gaps': str(_('Element types affected by gaps')),
                'goals': str(_('Enterprise architecture objectives per strategic goal')),
                'projects': str(_('Projects by status')),
                'empty': str(_('No data yet')),
                'heading': str(_('Enterprise Architecture Dashboard')),
            },
        }

    @api.model
    def get_model_map(self):
        """Reference model: layers > components, with the relations defined between components."""
        env = self.env
        env.flush_all()
        layers = env['ea.layer'].search([])
        comps = env['ea.component'].search([])
        rels = env['ea.component.relation'].search([])
        out_count, in_count = {}, {}
        for rel in rels:
            out_count[rel.source_type.id] = out_count.get(rel.source_type.id, 0) + 1
            in_count[rel.dest_type.id] = in_count.get(rel.dest_type.id, 0) + 1
        components, total = [], 0
        for comp in comps:
            model = comp.data_model_name
            count = env[model].search_count([]) if model and model in env else 0
            total += count
            components.append({
                'id': comp.id, 'name': comp.name, 'model': model, 'count': count,
                'layer': comp.layer_id.name, 'layer_id': comp.layer_id.id,
                'color': comp.background_color or '#337ab7', 'font_color': comp.font_color or '#fff',
                'out_count': out_count.get(comp.id, 0), 'in_count': in_count.get(comp.id, 0),
            })
        layer_of = {c['id']: c['layer_id'] for c in components}
        matrix = {}
        for rel in rels:
            key = '%s_%s' % (layer_of.get(rel.source_type.id), layer_of.get(rel.dest_type.id))
            matrix[key] = matrix.get(key, 0) + 1
        layer_rows = []
        for layer in layers:
            ids = [c['id'] for c in sorted(
                (c for c in components if c['layer_id'] == layer.id),
                key=lambda c: (comps.browse(c['id']).sequence, c['id']))]
            layer_rows.append({'id': layer.id, 'name': layer.name, 'color': layer.background_color or '#66c2ff',
                               'font_color': layer.font_color or '#141414', 'components': ids})
        return {
            'layers': [l for l in layer_rows if l['components']],
            'components': components,
            'relations': [{'id': r.id, 'name': r.name, 'source': r.source_type.id, 'dest': r.dest_type.id}
                          for r in rels],
            'matrix': matrix,
            'total_records': total,
            'titles': {
                'heading': str(_('Reference Model and Component Relations')),
                'view_map': str(_('Relations Map')),
                'view_matrix': str(_('Layer Matrix')),
                'view_list': str(_('Relations List')),
                'components': str(_('components')),
                'relations': str(_('relations')),
                'records': str(_('records')),
                'hint': str(_('Click a component to highlight its relations; double-click to open its records.')),
                'open': str(_('Open records')),
                'outgoing': str(_('Outgoing Relations')),
                'incoming': str(_('Incoming Relations')),
                'matrix_title': str(_('Number of relations between layers (from row to column)')),
                'matrix_hint': str(_('Rows are the source layer and columns the destination layer.')),
                'source': str(_('Source Component')),
                'relation': str(_('Relation')),
                'dest': str(_('Destination Component')),
            },
        }
