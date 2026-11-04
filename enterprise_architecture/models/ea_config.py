# -*- coding: utf-8 -*-
from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

from .ea_base import CHANGE_TYPE_SELECTION  # noqa: F401  (re-export for reports)


class EaLayer(models.Model):
    _name = 'ea.layer'
    _description = 'Enterprise Architecture Layer'
    _order = 'sequence, id'

    name = fields.Char(string='Name', required=True, translate=True)
    sequence = fields.Integer(string='Sequence', default=10)
    background_color = fields.Char(string='Background Color', default='#66c2ff')
    font_color = fields.Char(string='Font Color', default='#141414')
    component_ids = fields.One2many('ea.component', 'layer_id', string='Components')


class EaComponent(models.Model):
    _name = 'ea.component'
    _description = 'Enterprise Architecture Component'
    _order = 'layer_id, sequence, id'

    name = fields.Char(string='Name', required=True, translate=True)
    description = fields.Html(string='Description')
    sequence = fields.Integer(string='Sequence', default=10)
    layer_id = fields.Many2one('ea.layer', string='Layer', ondelete='set null')
    data_model_id = fields.Many2one('ir.model', string='Entities Data Model', ondelete='set null')
    data_model_name = fields.Char(string='Technical Name', related='data_model_id.model', store=True)
    component_type_ids = fields.One2many('ea.component.type', 'component_id', string='Component Types')
    component_type_ids_number = fields.Integer(string='# of Component Types',
                                               compute='_compute_component_type_ids_number')
    entity_type_ids = fields.One2many('ea.entity.type', 'component_id', string='Entity Type')
    incoming_rel_ids = fields.One2many('ea.component.relation', 'dest_type', string='Incoming Relations')
    outgoing_rel_ids = fields.One2many('ea.component.relation', 'source_type', string='Outgoing Relations')
    background_color = fields.Char(string='Background Color', default='#337ab7')
    font_color = fields.Char(string='Font Color', default='#141414')

    @api.depends('component_type_ids')
    def _compute_component_type_ids_number(self):
        for rec in self:
            rec.component_type_ids_number = len(rec.component_type_ids)


class EaComponentType(models.Model):
    _name = 'ea.component.type'
    _description = 'Enterprise Architecture Component Type'
    _order = 'sequence, id'

    name = fields.Char(string='Name', required=True, translate=True)
    sequence = fields.Integer(string='Sequence', default=10)
    component_id = fields.Many2one('ea.component', string='Component', ondelete='set null')


class EaComponentRelation(models.Model):
    _name = 'ea.component.relation'
    _description = 'Enterprise Architecture Component Relation'
    _order = 'sequence, id'

    sequence = fields.Integer(string='Sequence', default=10)
    name = fields.Char(string='Relation', required=True, translate=True)
    source_type = fields.Many2one('ea.component', string='Source Component', required=True, ondelete='cascade')
    dest_type = fields.Many2one('ea.component', string='Destination Component', required=True, ondelete='cascade')
    active = fields.Boolean(string='Active', default=True)


class EaEntityType(models.Model):
    _name = 'ea.entity.type'
    _description = 'Enterprise Architecture Element Type'
    _order = 'component_id, id'

    name = fields.Char(string='Name', required=True, translate=True)
    component_id = fields.Many2one('ea.component', string='Component', ondelete='set null')
    data_model_id = fields.Many2one('ir.model', string='Entities Data Model', required=True, ondelete='cascade')
    data_model_name = fields.Char(string='Model Name', related='data_model_id.model', store=True)
    sequence_id = fields.Many2one('ir.sequence', string='Sequence', copy=False)
    entity_ids_number = fields.Integer(string='# of Entities', compute='_compute_entity_ids_number')

    def _compute_entity_ids_number(self):
        for rec in self:
            model = rec.data_model_name
            if model and model in self.env:
                rec.entity_ids_number = self.env[model].with_context(active_test=False).search_count([])
            else:
                rec.entity_ids_number = 0

    def action_open_entities(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': self.name,
            'res_model': self.data_model_name,
            'view_mode': 'list,form',
        }


class EaEntityTags(models.Model):
    _name = 'ea.entity.tags'
    _description = 'Enterprise Architecture Tag'

    name = fields.Char(string='Tag Name', required=True)
    color = fields.Integer(string='Color')


class EaEntityChannel(models.Model):
    _name = 'ea.entity.channel'
    _description = 'Beneficiary Channel'
    _order = 'sequence, id'

    name = fields.Char(string='Name', required=True)
    description = fields.Html(string='Description')
    ref = fields.Char(string='Reference')
    sequence = fields.Integer(string='Sequence', default=10)


class EaCybersecurityVendor(models.Model):
    _name = 'ea.cybersecurity.vendor'
    _description = 'Service Provider'

    name = fields.Char(string='Name', required=True)


class EaApplicationLanguage(models.Model):
    _name = 'ea.entity.application.language'
    _description = 'Programming Language'

    name = fields.Char(string='Name', required=True)
    version_ids = fields.One2many('ea.entity.application.language.version', 'lang_id', string='Versions')


class EaApplicationLanguageVersion(models.Model):
    _name = 'ea.entity.application.language.version'
    _description = 'Programming Language Version'

    name = fields.Char(string='Name', required=True)
    lang_id = fields.Many2one('ea.entity.application.language', string='Development Language',
                              required=True, ondelete='cascade')


class EaApplicationFramework(models.Model):
    _name = 'ea.entity.application.framework'
    _description = 'Development Framework'

    name = fields.Char(string='Name', required=True)


class EaApplicationTool(models.Model):
    _name = 'ea.entity.application.tool'
    _description = 'Application Development Tool'

    name = fields.Char(string='Name', compute='_compute_name', store=True)
    lang_id = fields.Many2one('ea.entity.application.language', string='Development Language')
    version_id = fields.Many2one('ea.entity.application.language.version', string='Development Language Version',
                                 domain="[('lang_id', '=', lang_id)]")
    framework_id = fields.Many2one('ea.entity.application.framework', string='Development Framework')
    application_id = fields.Many2one('ea.entity.application', string='Application', ondelete='cascade')

    @api.depends('lang_id', 'version_id', 'framework_id')
    def _compute_name(self):
        for rec in self:
            bits = [rec.lang_id.name, rec.version_id.name, rec.framework_id.name]
            rec.name = ' / '.join(b for b in bits if b) or _('Tool')


class EaTransition(models.Model):
    _name = 'ea.transition'
    _description = 'Roadmap Transition'
    _order = 'sequence, start_date, id'

    name = fields.Char(string='Name', required=True)
    sequence = fields.Integer(string='Sequence', default=10)
    active = fields.Boolean(string='Active', default=True)
    fold = fields.Boolean(string='Folded in Kanban')
    start_date = fields.Date(string='Start Date', required=True)
    end_date = fields.Date(string='End Date', required=True)
    current_transition = fields.Boolean(string='Current Transition ?', compute='_compute_current')
    quarter_count = fields.Integer(string='Quarter Count', compute='_compute_quarter_count')

    @api.constrains('start_date', 'end_date')
    def _check_dates(self):
        for rec in self:
            if rec.start_date and rec.end_date and rec.end_date < rec.start_date:
                raise ValidationError(_('The end date must be after the start date.'))

    def _compute_current(self):
        today = fields.Date.context_today(self)
        for rec in self:
            rec.current_transition = bool(rec.start_date and rec.end_date and rec.start_date <= today <= rec.end_date)

    @api.depends('start_date', 'end_date')
    def _compute_quarter_count(self):
        for rec in self:
            if rec.start_date and rec.end_date:
                days = (rec.end_date - rec.start_date).days
                rec.quarter_count = max(1, round(days / 91.25))
            else:
                rec.quarter_count = 0


class EaGapEntity(models.Model):
    """A component (of any element model) affected by a gap."""
    _name = 'ea.gap.entity'
    _description = 'Gap Related Component'

    gap_id = fields.Many2one('ea.entity.gap', string='Gap', required=True, ondelete='cascade')
    entity = fields.Reference(selection='_selection_entity', string='Related Component', required=True)

    @api.model
    def _selection_entity(self):
        from .ea_constants import ENTITY_MODELS
        return [(model, self.env[model]._description) for model in ENTITY_MODELS if model in self.env]


class EaValueChainActivity(models.Model):
    _name = 'ea.entity.value.chain.activities'
    _description = 'Value Chain Activity'
    _order = 'sequence, id'

    chain_id = fields.Many2one('ea.entity.value.chain', string='Chain', ondelete='cascade')
    sequence = fields.Integer(string='Sequence', default=10)
    code = fields.Char(string='Code')
    name = fields.Char(string='Name', required=True)
    description = fields.Text(string='Description')
    activity_type = fields.Selection([
        ('supportive_activities', 'Supportive Activities'),
        ('core_activities', 'Core Activities'),
        ('managerial_activities', 'Managerial Activities'),
    ], string='Activity Type', required=True, default='core_activities')


class EaValueStreamStage(models.Model):
    _name = 'ea.entity.value.stream.stages'
    _description = 'Value Stream Stage'
    _order = 'sequence, id'

    value_stream_id = fields.Many2one('ea.entity.value.stream', string='Value Stream', ondelete='cascade')
    sequence = fields.Integer(string='Sequence', default=10)
    name = fields.Char(string='Name', required=True)
    code = fields.Char(string='Code')
    process_group_ids = fields.Many2many('ea.entity.process.group', 'ea_rel_vstage_pgroup', 'stage_id', 'pgroup_id',
                                         string='Process Group')
    organization_unit_ids = fields.Many2many('ea.entity.organization.unit', 'ea_rel_vstage_org', 'stage_id',
                                             'org_id', string='Stage Owner')
    capabilities_ids = fields.Many2many('ea.entity.business.capability', 'ea_rel_vstage_cap', 'stage_id', 'cap_id',
                                        string='Capabilities')
    description = fields.Text(string='Description')


class EaJourneyGap(models.Model):
    _name = 'ea.entity.journey.gap'
    _description = 'Beneficiary Journey Gap'

    name = fields.Char(string='Name', required=True)
    description = fields.Html(string='Description')
    journey_id = fields.Many2one('ea.entity.journey', string='Journey', ondelete='cascade')
    step_id = fields.Many2one('ea.entity.step', string='Step', ondelete='cascade')
    expected_impact = fields.Selection([('high', 'High'), ('medium', 'Medium'), ('low', 'Low')],
                                       string='Expected Impact')
    feasibility = fields.Selection([('high', 'High'), ('medium', 'Medium'), ('low', 'Low')], string='Feasibility')
    priority = fields.Selection([('high', 'High'), ('medium', 'Medium'), ('low', 'Low')], string='Priority')


class EaDataElement(models.Model):
    _name = 'ea.entity.data.element'
    _description = 'Logical Data Component'

    name = fields.Char(string='Name', required=True)
    description = fields.Html(string='Description')
    data_element_type = fields.Selection([('structured', 'Structured'), ('unstructured', 'UnStructured')],
                                         string='Data Element Type')


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    project_ea_related = fields.Selection([('one', 'One'), ('many', 'Many')], string='EA Development Projects',
                                          config_parameter='enterprise_architecture.project_ea_related',
                                          default='many')
