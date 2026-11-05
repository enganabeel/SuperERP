# -*- coding: utf-8 -*-
from markupsafe import Markup, escape

from odoo import _, api, fields, models
from odoo.exceptions import UserError

STATE_SELECTION = [
    ('draft', 'Draft'),
    ('in_review', 'In-Review'),
    ('posted', 'Posted'),
    ('to_be_reviewed', 'To Be Reviewed'),
]
CHANGE_TYPE_SELECTION = [
    ('none', 'Idea'),
    ('new', 'Planned'),
    ('change', 'Build'),
    ('active', 'Active'),
    ('maintain', 'Maintain'),
    ('optimize', 'Optimize'),
    ('cancel', 'Sunset'),
    ('old', 'Retired'),
]
PRIORITY_SELECTION = [('0', 'Normal'), ('1', 'Middle'), ('2', 'Urgent'), ('3', 'Very urgent')]

# fields that are never rendered as "related components" in the flow view
_FLOW_SKIP = {
    'type_id', 'component_id', 'layer_id', 'transition_id', 'tags_ids', 'gap_ids', 'message_ids',
    'message_follower_ids', 'message_partner_ids', 'activity_ids', 'create_uid', 'write_uid',
    'version_parent_entity_id', 'version_previous_entity_id', 'version_next_entity_id', 'version_entity_ids',
    'currency_id', 'message_main_attachment_id', 'activity_user_id', 'activity_type_id',
    'activity_calendar_event_id', 'website_message_ids', 'rating_ids',
}


class EaEntityBase(models.Model):
    """Common behaviour of every Enterprise Architecture element.

    Every element model (business capability, application, project...) inherits
    this model by prototype inheritance, so each one gets its own table.
    """
    _name = 'ea.entity.base'
    _description = 'Enterprise Architecture Element'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'layer_sequence, component_sequence, sequence, id'

    name = fields.Char(string='Name', required=True, tracking=True)
    description = fields.Html(string='Description')
    ref = fields.Char(string='Reference', readonly=True, copy=False, index=True)
    code = fields.Char(string='Code')
    sequence = fields.Integer(string='Sequence', default=10)
    active = fields.Boolean(string='Active', default=True)
    state = fields.Selection(STATE_SELECTION, string='State', default='draft', required=True, copy=False,
                             tracking=True)
    state_a = fields.Selection(STATE_SELECTION, string='State A', compute='_compute_state_ab')
    state_b = fields.Selection(STATE_SELECTION, string='State B', compute='_compute_state_ab')
    type_id = fields.Many2one('ea.entity.type', string='Entity Type', default=lambda self: self._default_type(),
                              index=True)
    component_id = fields.Many2one('ea.component', string='Component', related='type_id.component_id',
                                   store=True, index=True)
    layer_id = fields.Many2one('ea.layer', string='Layer', related='type_id.component_id.layer_id',
                               store=True, index=True)
    layer_sequence = fields.Integer(string='Layer Sequence', related='type_id.component_id.layer_id.sequence',
                                    store=True)
    component_sequence = fields.Integer(string='Component Sequence', related='type_id.component_id.sequence',
                                        store=True)
    has_changes = fields.Boolean(string='Has Changes?', compute='_compute_has_changes')
    change_description = fields.Html(string='Change Description')
    change_type = fields.Selection(CHANGE_TYPE_SELECTION, string='Change Type', default='none', tracking=True,
                                   index=True)
    need_review = fields.Boolean(string='Need a Review', compute='_compute_need_review')
    priority = fields.Selection(PRIORITY_SELECTION, string='Priority', default='0')
    tags_ids = fields.Many2many('ea.entity.tags', string='Tags')
    gap_ids = fields.Many2many('ea.entity.gap', string='Gaps')
    gap_ids_number = fields.Integer(string='Gap Ids Number', compute='_compute_gap_ids_number')
    transition_id = fields.Many2one('ea.transition', string='Transition', index=True)

    # ------------------------------------------------------------------ defaults / computes
    @api.model
    def _default_type(self):
        if self._name == 'ea.entity.base':
            return False
        return self.env['ea.entity.type'].search([('data_model_name', '=', self._name)], limit=1)

    @api.depends('state')
    def _compute_state_ab(self):
        for rec in self:
            rec.state_a = rec.state if rec.state != 'to_be_reviewed' else False
            rec.state_b = 'to_be_reviewed' if rec.state == 'to_be_reviewed' else False

    @api.depends('change_description')
    def _compute_has_changes(self):
        for rec in self:
            rec.has_changes = bool(rec.change_description)

    @api.depends('state')
    def _compute_need_review(self):
        for rec in self:
            rec.need_review = rec.state == 'to_be_reviewed'

    @api.depends('gap_ids')
    def _compute_gap_ids_number(self):
        for rec in self:
            rec.gap_ids_number = len(rec.gap_ids)

    # ------------------------------------------------------------------ ORM
    @api.model_create_multi
    def create(self, vals_list):
        type_model = self.env['ea.entity.type']
        for vals in vals_list:
            if not vals.get('ref'):
                etype = type_model.browse(vals['type_id']) if vals.get('type_id') else self._default_type()
                if etype and etype.sequence_id:
                    vals['ref'] = etype.sequence_id.next_by_id()
        return super().create(vals_list)

    def write(self, vals):
        if (not self.env.context.get('ea_skip_review') and 'state' not in vals
                and {'name', 'description', 'change_description'} & set(vals)):
            posted = self.filtered(lambda r: r.state == 'posted')
            res = super().write(vals)
            if posted:
                posted.with_context(ea_skip_review=True).write({'state': 'to_be_reviewed'})
            return res
        return super().write(vals)

    # ------------------------------------------------------------------ workflow
    def action_review(self):
        self.write({'state': 'in_review'})

    def action_post(self):
        self.write({'state': 'posted'})

    def action_draft(self):
        self.write({'state': 'draft'})

    def action_entity_gap(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': _('Gaps'),
            'res_model': 'ea.entity.gap',
            'view_mode': 'list,form',
            'domain': [('id', 'in', self.gap_ids.ids)],
        }

    def action_new_version(self):
        self.ensure_one()
        if 'version_parent_entity_id' not in self._fields:
            raise UserError(_('This element type does not support versions.'))
        parent = self.version_parent_entity_id or self
        new = self.copy({
            'version_parent_entity_id': parent.id,
            'version_previous_entity_id': self.id,
            'state': 'draft',
            'change_type': 'change',
        })
        self.write({'version_next_entity_id': new.id})
        return {
            'type': 'ir.actions.act_window',
            'res_model': self._name,
            'res_id': new.id,
            'view_mode': 'form',
        }

    def action_set_status(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': _('Set Status'),
            'res_model': 'ea.entity.status.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_res_model': self._name,
                'default_res_id': self.id,
                'default_change_type': self.change_type,
                'default_change_description': self.change_description,
            },
        }

    def action_open_ea_model_diagram(self):
        self.ensure_one()
        wizard = self.env['ea.entity.flow.wizard'].create({'res_model': self._name, 'res_id': self.id})
        return {
            'type': 'ir.actions.act_window',
            'name': _('View Flow'),
            'res_model': 'ea.entity.flow.wizard',
            'res_id': wizard.id,
            'view_mode': 'form',
            'target': 'new',
        }


class EaEntityFlowWizard(models.TransientModel):
    """Shows an element and everything that is connected to it."""
    _name = 'ea.entity.flow.wizard'
    _description = 'Enterprise Architecture Element Flow'

    res_model = fields.Char(required=True)
    res_id = fields.Integer(required=True)
    flow_html = fields.Html(string='Flow', compute='_compute_flow_html', sanitize=False)

    @api.depends('res_model', 'res_id')
    def _compute_flow_html(self):
        for wiz in self:
            wiz.flow_html = wiz._build_flow()

    def _component_of(self, model_name):
        return self.env['ea.component'].search([('data_model_name', '=', model_name)], limit=1)

    def _build_flow(self):
        self.ensure_one()
        env = self.env
        record = env[self.res_model].browse(self.res_id).exists()
        if not record:
            return Markup('')
        comp = self._component_of(self.res_model)
        relations = {}
        for rel in env['ea.component.relation'].search([('source_type', '=', comp.id)] if comp else [('id', '=', 0)]):
            relations.setdefault(rel.dest_type.id, []).append(rel.name)
        groups = []
        for fname, field in record._fields.items():
            if (fname in _FLOW_SKIP or field.type not in ('many2one', 'many2many', 'one2many')
                    or not field.comodel_name or not field.comodel_name.startswith('ea.')):
                continue
            related = record[fname]
            if not related:
                continue
            gcomp = self._component_of(field.comodel_name)
            groups.append({
                'label': field.string, 'recs': related[:25], 'total': len(related),
                'bg': (gcomp.background_color if gcomp else None) or '#DCE6F2',
                'fg': (gcomp.font_color if gcomp else None) or '#1F2933',
                'verb': ' / '.join(relations.get(gcomp.id, [])) if gcomp else '',
                'comp': gcomp.name if gcomp else '',
            })
        layer = comp.layer_id if comp else env['ea.layer']
        lbg = layer.background_color or '#9FB8D6'
        lfg = layer.font_color or '#1F2933'
        state_label = dict(record._fields['state']._description_selection(env)).get(record.state, '')
        css = Markup(
            '<style>.o_ea_flow{font-family:inherit;padding:6px 4px 14px}'
            '.o_ea_flow_center{display:flex;flex-direction:column;align-items:center}'
            '.o_ea_flow_node{min-width:260px;max-width:90%;padding:14px 28px;border-radius:12px;text-align:center;'
            'box-shadow:0 2px 8px rgba(0,0,0,.12);border:1px solid rgba(0,0,0,.1)}'
            '.o_ea_flow_ref{font-size:12px;opacity:.75;letter-spacing:.3px}'
            '.o_ea_flow_name{font-size:20px;font-weight:700;line-height:1.35;margin:2px 0 6px}'
            '.o_ea_flow_meta{display:flex;gap:6px;justify-content:center;flex-wrap:wrap;font-size:12px}'
            '.o_ea_flow_meta span{background:rgba(255,255,255,.55);border-radius:10px;padding:1px 10px}'
            '.o_ea_flow_stem{width:2px;height:22px;background:#B8C2CF}'
            '.o_ea_flow_groups{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px;'
            'margin-top:0;padding-top:10px}'
            '.o_ea_flow_card{position:relative;border:1px solid #DDE3EA;border-radius:10px;background:#fff;overflow:hidden;'
            'box-shadow:0 1px 3px rgba(0,0,0,.06)}'
            '.o_ea_flow_head{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:7px 12px;'
            'font-weight:700;font-size:14px}'
            '.o_ea_flow_count{background:rgba(255,255,255,.65);border-radius:10px;padding:0 9px;font-size:12px}'
            '.o_ea_flow_verb{padding:3px 12px 0;font-size:11px;color:#6B7785}'
            '.o_ea_flow_chips{display:flex;flex-wrap:wrap;gap:6px;padding:8px 12px 12px}'
            '.o_ea_flow_chip{padding:3px 11px;border-radius:14px;font-size:13px;border:1px solid rgba(0,0,0,.1)}'
            '.o_ea_flow_empty{text-align:center;color:#6B7785;margin-top:16px}</style>')
        parts = [css, Markup('<div class="o_ea_flow"><div class="o_ea_flow_center">')]
        parts.append(Markup(
            '<div class="o_ea_flow_node" style="background:%s;color:%s"><div class="o_ea_flow_ref">%s</div>'
            '<div class="o_ea_flow_name">%s</div><div class="o_ea_flow_meta">%s%s%s</div></div>')
            % (escape(lbg), escape(lfg), escape(record.ref or ''), escape(record.display_name or ''),
               Markup('<span>%s</span>') % escape(layer.name) if layer else Markup(''),
               Markup('<span>%s</span>') % escape(comp.name) if comp else Markup(''),
               Markup('<span>%s</span>') % escape(state_label) if state_label else Markup('')))
        if groups:
            parts.append(Markup('<div class="o_ea_flow_stem"></div>'))
        parts.append(Markup('</div>'))
        if not groups:
            parts.append(Markup('<p class="o_ea_flow_empty">%s</p>') % _('No related elements.'))
        else:
            parts.append(Markup('<div class="o_ea_flow_groups">'))
            for g in groups:
                chips = Markup('').join(
                    Markup('<span class="o_ea_flow_chip" style="background:%s;color:%s">%s</span>')
                    % (escape(g['bg']), escape(g['fg']), escape(r.display_name or '')) for r in g['recs'])
                more = (Markup('<span class="o_ea_flow_chip" style="background:#F1F3F6;color:#6B7785">+%s</span>')
                        % (g['total'] - len(g['recs']))) if g['total'] > len(g['recs']) else Markup('')
                verb = Markup('<div class="o_ea_flow_verb">%s</div>') % escape(g['verb']) if g['verb'] else Markup('')
                parts.append(Markup(
                    '<div class="o_ea_flow_card"><div class="o_ea_flow_head" style="background:%s;color:%s">'
                    '<span>%s</span><span class="o_ea_flow_count">%s</span></div>%s'
                    '<div class="o_ea_flow_chips">%s%s</div></div>')
                    % (escape(g['bg']), escape(g['fg']), escape(g['label']), g['total'], verb, chips, more))
            parts.append(Markup('</div>'))
        parts.append(Markup('</div>'))
        return Markup('').join(parts)


class EaEntityStatusWizard(models.TransientModel):
    _name = 'ea.entity.status.wizard'
    _description = 'Set Element Status'

    res_model = fields.Char(required=True)
    res_id = fields.Integer(required=True)
    change_type = fields.Selection(CHANGE_TYPE_SELECTION, string='Change Type', required=True)
    change_description = fields.Html(string='Change Description')

    def action_apply(self):
        self.ensure_one()
        record = self.env[self.res_model].browse(self.res_id).exists()
        if record:
            record.with_context(ea_skip_review=True).write({
                'change_type': self.change_type,
                'change_description': self.change_description,
            })
        return {'type': 'ir.actions.act_window_close'}
