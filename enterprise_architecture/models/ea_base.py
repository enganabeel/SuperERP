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

    def _build_flow(self):
        self.ensure_one()
        record = self.env[self.res_model].browse(self.res_id).exists()
        if not record:
            return Markup('')
        groups = []
        for fname, field in record._fields.items():
            if (fname in _FLOW_SKIP or field.type not in ('many2one', 'many2many', 'one2many')
                    or not field.comodel_name or not field.comodel_name.startswith('ea.')):
                continue
            related = record[fname]
            if not related:
                continue
            groups.append((field.string, related[:25], len(related)))
        box = ('display:inline-block;margin:3px;padding:4px 10px;border:1px solid #337ab7;'
               'border-radius:4px;background:#eef6fc;font-size:12px;')
        parts = [Markup(
            '<div style="padding:10px;text-align:center"><div style="display:inline-block;padding:10px 24px;'
            'background:#337ab7;color:#fff;border-radius:6px;font-weight:bold;font-size:15px">%s %s</div></div>'
        ) % (escape(record.ref or ''), escape(record.display_name or ''))]
        if not groups:
            parts.append(Markup('<p class="text-muted text-center">%s</p>') % _('No related elements.'))
        for label, recs, total in groups:
            items = Markup('').join(Markup('<span style="%s">%s</span>') % (box, escape(r.display_name or ''))
                                    for r in recs)
            more = Markup(' <span class="text-muted">+%s</span>') % (total - len(recs)) if total > len(recs) else ''
            parts.append(Markup('<div style="margin:6px 0"><strong>%s (%s)</strong><div>%s%s</div></div>')
                         % (escape(label), total, items, more))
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
