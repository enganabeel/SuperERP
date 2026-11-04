# -*- coding: utf-8 -*-
# Generated element models - do not edit by hand, regenerate instead.
from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

SEL_STATE = [
    ('draft', 'Draft'),
    ('in_review', 'In-Review'),
    ('posted', 'Posted'),
    ('to_be_reviewed', 'To Be Reviewed'),
]
SEL_CHANGE_TYPE = [
    ('none', 'Idea'),
    ('new', 'Planned'),
    ('change', 'Build'),
    ('active', 'Active'),
    ('maintain', 'Maintain'),
    ('optimize', 'Optimize'),
    ('cancel', 'Sunset'),
    ('old', 'Retired'),
]
SEL_PRIORITY = [
    ('0', 'Normal'),
    ('1', 'Middle'),
    ('2', 'Urgent'),
    ('3', 'Very urgent'),
]
SEL_GOAL_TYPE = [
    ('strategic_goals', 'Strategic Goals'),
    ('digital_transformation_goals', 'Digital Transformation Goals'),
    ('enterprise_architecture_goals', 'Enterprise Architecture Goals'),
]
SEL_LEVEL5 = [
    ('0', 'None'),
    ('1', 'Very Low'),
    ('2', 'Low'),
    ('3', 'Medium'),
    ('4', 'High'),
    ('5', 'Very High'),
]
SEL_INDICATOR_TYPE = [
    ('strategic_indicator', 'Strategic Indicator'),
    ('operation_indicator', 'Operation Indicator'),
]
SEL_CAPACITY_CLASSIFICATION = [
    ('org_admin_bs_capabilities', 'Organizational and Administrative Business Capabilities'),
    ('core_bs_capabilities', 'Core Business Capabilities'),
    ('support_bs_capabilities', 'Support Business Capabilities'),
]
SEL_SUPPORTING_TYPES = [
    ('operational_capabilities', 'Operational Capabilities'),
    ('enabling_capabilities', 'Enabling Capabilities'),
]
SEL_MATURITY3 = [
    ('high', 'High'),
    ('medium', 'Medium'),
    ('low', 'Low'),
]
SEL_PROCEDURE_CLASSIFICATION = [
    ('major', 'Major'),
    ('sub', 'Sub'),
]
SEL_PROCESS_AUTOMATION = [
    ('partially_automated', 'Partially Automated'),
    ('fully_automated', 'Fully Automated'),
    ('not_automated', 'Not Automated'),
]
SEL_SERVICE_AUTOMATION = [
    ('fully_automated', 'Fully Automated'),
    ('partially_automated', 'Partially Automated'),
    ('non_automated', 'Non-Automated'),
]
SEL_TIME_UNIT = [
    ('day', 'Day'),
    ('hour', 'Hour'),
]
SEL_SERVICE_TYPE = [
    ('basic', 'Basic Service'),
    ('sub_service', 'Sub Service'),
]
SEL_SERVICE_CLASSIFICATION = [
    ('main', 'Main service'),
    ('support', 'Support service'),
]
SEL_MATURITY_LEVEL = [
    ('traditional', 'Traditional'),
    ('informatics', 'Informatics'),
    ('interactive', 'Interactive'),
    ('procedural', 'Procedural'),
    ('integrative', 'Integrative'),
]
SEL_TYPE_ACCORDING_BENEFICIARY = [
    ('G-G', 'Government - Government'),
    ('G-B', 'Government - Business'),
    ('G-C', 'Government - Individuals'),
]
SEL_GEOGRAPHICAL_COVERAGE = [
    ('one_region', 'One region'),
    ('one_city', 'One city'),
    ('all_region', 'All region'),
]
SEL_BENEFICIARIES_NUMBER = [
    ('1_100000', 'From 1 to 100,000'),
    ('100000_1000000', 'From 100,000 to 1,000,000'),
    ('more_then_million', 'More then million'),
]
SEL_REPEATED_USE = [
    ('daily', 'Daily'),
    ('weekly', 'Weekly'),
    ('every_quarter', 'Quarterly'),
    ('annually', 'Annually'),
    ('every_two_years', 'Every 2 years'),
    ('every_five_years', 'Every 5 years'),
    ('if_necessary', 'If necessary'),
]
SEL_BUSINESS_SERVICE_CLASSIFICATION = [
    ('administrative', 'Administrative'),
    ('core', 'Core'),
    ('support', 'Support'),
]
SEL_PROCESS_GROUP_TYPE = [
    ('supportive', 'Supportive'),
    ('core', 'Core'),
    ('managerial', 'Managerial'),
]
SEL_POLICY_TYPE = [
    ('domestic_policy', 'Domestic Policy'),
    ('foreign_governmental_policy', 'Foreign / Governmental Policy'),
]
SEL_POLICY_STATUS = [
    ('active', 'Active'),
    ('suspended', 'Suspended'),
    ('cancelled', 'Cancelled'),
]
SEL_MODEL_TYPE = [
    ('service_request_form', 'Service Request Form'),
    ('data_enumeration_form', 'Data Enumeration Form'),
    ('guide', 'Guide'),
    ('policy', 'Policy'),
]
SEL_MAIN_STAGE = [
    ('pre_product', 'Pre-Service/Product Stage'),
    ('during_product', 'Service/Product Acquisition Stage'),
    ('post_product', 'Post-Service/Product Stage'),
]
SEL_NATIONALITY = [
    ('sa', 'Saudi Arabia'),
    ('foreigner', 'Foreigner'),
]
SEL_GENDER = [
    ('male', 'Male'),
    ('female', 'Female'),
]
SEL_GEOGRAPHICAL_LOCATION = [
    ('in_sa', 'In Saudi Arabia'),
    ('out_sa', 'Out Saudi Arabia'),
]
SEL_BENEFICIARY_TYPE = [
    ('individual', 'Individuals'),
    ('business', 'Business'),
    ('government', 'Government'),
    ('international', 'International'),
    ('non_profit', 'Non-Profit Sector'),
]
SEL_INTRODUCTION_METHOD = [
    ('purchase', 'Purchase'),
    ('dissemination', 'Dissemination from other agencies'),
    ('outsourcing', 'Outsourcing Development'),
    ('self', 'Self-Development'),
    ('other', 'Others'),
]
SEL_APPLICATION_DOMAIN = [
    ('acquisition', 'Acquisition Management'),
    ('customer', 'Customer Service'),
    ('emergency', 'Emergency Management'),
    ('financial', 'Financial Management'),
    ('grants', 'Grants Management'),
    ('workforce', 'Workforce Management'),
    ('hr', 'Human Resource Management'),
    ('legal', 'Legal'),
    ('physical', 'Physical Safety'),
    ('asset', 'Property and Asset Management'),
    ('security', 'Security Management'),
    ('systems', 'Systems Management'),
]
SEL_APPLICATION_USER_INTERFACE = [
    ('web', 'Web Based Application'),
    ('window', 'Window Based Application'),
    ('other', 'Others'),
]
SEL_TYPE_SERVICE = [
    ('core', 'Core Business Services'),
    ('supportive', 'Supportive Business Services'),
    ('internal', 'Internal Use Only'),
]
SEL_CLOUD_PLAN = [
    ('yes', 'Yes'),
    ('no', 'No'),
    ('already', 'Already Adopted'),
    ('other', 'Dont Know'),
]
SEL_DATA_CLASSIFICATION = [
    ('secret', 'Secret'),
    ('top_secret', 'Top Secret'),
    ('restricted', 'Restricted'),
    ('public', 'Public'),
]
SEL_HOW_TO_CONNECT = [
    ('web_services', 'Web Services'),
    ('web_api', 'Web API'),
    ('db_link', 'DB Link'),
    ('SMTP', 'SMTP'),
    ('SFTP', 'SFTP'),
    ('point_to_point', 'Point-to-Point'),
]
SEL_CONNECTION_TYPE = [
    ('GSB', 'GSB'),
    ('GSN', 'GSN'),
    ('integration_platform_name', 'Integration Platform Name'),
    ('direct', 'Direct'),
]
SEL_LINK_RANGE = [
    ('indoor', 'Indoor'),
    ('outdoor', 'Outdoor'),
]
SEL_THE_CLASS = [
    ('access_app', 'Access Application Layer'),
    ('core_app', 'Core Application Layer'),
    ('supporting_app', 'Supporting Application Layer'),
    ('data_related_app', 'Data-Related Application Layer'),
    ('infrastructure_related_app', 'Infrastructure-Related Application Layer'),
    ('security_related_app', 'Security-Related Application Layer'),
    ('integration_related_app', 'Integration Application Layer'),
]
SEL_DEVELOPMENT_TYPE = [
    ('cost', 'Cost'),
    ('bespoke', 'Bespoke'),
]
SEL_SOURCE_TYPE = [
    ('outsourcing_development', 'Outsourcing Development'),
    ('in_house_development', 'In-House Development'),
    ('managed_by_third_party', 'Managed By Third Party'),
]
SEL_IMPORTANCE = [
    ('critical', 'Critical'),
    ('high', 'High'),
    ('medium', 'Medium'),
    ('low', 'Low'),
]
SEL_APPLICATION_STATUS = [
    ('under_development', 'Under Development'),
    ('phase_in', 'Phase In'),
    ('active', 'Active'),
    ('phase_out', 'Phase Out'),
    ('retired', 'Retired'),
]
SEL_DATA_FORMAT = [
    ('text', 'Text'),
    ('number', 'Number'),
    ('decimal', 'Decimal'),
    ('percentage', 'Percentage'),
    ('fraction', 'Fraction'),
    ('date', 'Date'),
    ('time', 'Time'),
    ('datetime', 'Date and Time'),
]
SEL_HARDWARE_TYPE = [
    ('server', 'Server'),
    ('storage', 'Storage'),
    ('security', 'Security tool'),
    ('backup', 'Backup tool'),
    ('other', 'Others'),
]
SEL_HW_DETAIL_SERVER = [
    ('server_1', 'Unix'),
    ('server_2', 'NT(Windows)'),
    ('server_3', 'Linux'),
    ('server_4', 'Mainframe'),
    ('other', 'Others'),
]
SEL_HW_DETAIL_STORAGE = [
    ('storage_1', 'SAN Storage'),
    ('storage_2', 'NAS Storage'),
    ('other', 'Others'),
]
SEL_HW_DETAIL_SECURITY = [
    ('security_1', 'Firewall'),
    ('security_2', 'IPS/IDS'),
    ('security_3', 'VPN'),
    ('security_4', 'DDos'),
    ('other', 'Others'),
]
SEL_HW_DETAIL_BACKUP = [
    ('backup_1', 'Tape library'),
    ('backup_2', 'VTL'),
    ('other', 'Others'),
]
SEL_HW_DETAIL_OTHER = [
    ('other', 'Others'),
]
SEL_HW_VENDOR = [
    ('1', 'HP'),
    ('2', 'IBM'),
    ('3', 'SUN'),
    ('4', 'FUJITSU'),
    ('5', 'DELL'),
    ('6', 'HITACHI'),
    ('7', 'INTEL'),
    ('8', 'EMC'),
    ('9', 'DROCADE'),
    ('10', 'McDATA'),
    ('11', 'ADIC'),
    ('12', 'Overland'),
    ('13', 'Quantum'),
    ('other', 'Others'),
]
SEL_OS_NAME = [
    ('1', 'AIX'),
    ('2', 'Linux'),
    ('3', 'Windows'),
    ('4', 'HP Unix'),
    ('5', 'Solaris'),
    ('other', 'Others'),
]
SEL_BUSINESS_SEVERITY = [
    ('m_critical', 'Mission Critical'),
    ('critical', 'Critical'),
    ('medium', 'Medium'),
    ('low', 'Low'),
]
SEL_SOFTWARE_TYPE = [
    ('1', 'Operating system'),
    ('2', 'WEB/WAS'),
    ('3', 'Middle ware'),
    ('4', 'DBMS'),
    ('5', 'Modeling tool'),
    ('6', 'Graphic tool'),
    ('7', 'Mail'),
    ('8', 'Virus Vaccine'),
    ('other', 'Others'),
]
SEL_SOFTWARE_VENDOR = [
    ('1', 'CentOS'),
    ('2', 'HP'),
    ('3', 'IBM'),
    ('4', 'Microsoft'),
    ('5', 'RedHat'),
    ('6', 'Oracle'),
    ('7', 'SUSE'),
    ('8', 'VMware'),
    ('9', 'Apache'),
    ('10', 'MySQL'),
    ('11', 'SAP'),
    ('12', 'PostgreSQL'),
    ('other', 'Others'),
]
SEL_LICENSE_POLICY = [
    ('user', 'User'),
    ('cpu', 'CPU'),
    ('server', 'Server'),
    ('site', 'Site'),
    ('simultaneous', 'Simultaneous Access'),
    ('other', 'Others'),
]
SEL_ACTIVITY_TYPE = [
    ('supportive_activities', 'Supportive Activities'),
    ('core_activities', 'Core Activities'),
    ('managerial_activities', 'Managerial Activities'),
]
SEL_PROJECT_TYPE = [
    ('consult', 'Consulting'),
    ('develop', 'Development'),
    ('purchase', 'Purchasing'),
    ('maintain', 'Maintenance & Operation'),
    ('license', 'Licensing'),
    ('other', 'Others'),
]
SEL_PROJECT_STATUS = [
    ('prepare', 'In Preparation'),
    ('ongoing', 'Ongoing'),
    ('close', 'Closed'),
]
SEL_PROJECT_STAGE = [
    ('init', 'Initial Study'),
    ('design', 'Design Phase'),
    ('exec', 'Execution Phase'),
]
SEL_HML = [
    ('high', 'High'),
    ('medium', 'Medium'),
    ('low', 'Low'),
]
SEL_DATA_ELEMENT_TYPE = [
    ('structured', 'Structured'),
    ('unstructured', 'UnStructured'),
]
SEL_SYNC_MODE = [
    ('push', 'Push'),
    ('pull', 'Pull'),
]


class EaApplicationInfo(models.AbstractModel):
    _name = 'ea.entity.application.info'
    _description = 'Application Information'

    introduction_method = fields.Selection(SEL_INTRODUCTION_METHOD, string='Introduction method')
    purpose = fields.Char(string='Purpose')
    application_domain = fields.Selection(SEL_APPLICATION_DOMAIN, string='Application Domain')
    application_user_interface = fields.Selection(SEL_APPLICATION_USER_INTERFACE, string='Application User Interface')
    type_service = fields.Selection(SEL_TYPE_SERVICE, string='Type of Service Delivered')
    related_law = fields.Char(string='Related Law')
    currency_id = fields.Many2one('res.currency', string='Currency', required=True, ondelete='cascade', default=lambda self: self.env.company.currency_id)
    total_development_cost = fields.Monetary(string='Total Development Cost', currency_field='currency_id')
    annual_maintenance_cost = fields.Monetary(string='Annual Maintenance Cost', currency_field='currency_id')
    cloud_plan = fields.Selection(SEL_CLOUD_PLAN, string='Cloud Plan')
    the_class = fields.Selection(SEL_THE_CLASS, string='The Class')
    beneficiary = fields.Char(string='Beneficiary')
    users_number = fields.Char(string='Number of users')
    app_owner_id = fields.Many2one('ea.entity.organization.unit', string='App Owner')
    development_type = fields.Selection(SEL_DEVELOPMENT_TYPE, string='Type of development')
    source_type = fields.Selection(SEL_SOURCE_TYPE, string='Source Type')
    contractor_id = fields.Many2one('ea.cybersecurity.vendor', string='Contractor')
    app_link = fields.Char(string='App Link')
    auth_type = fields.Char(string='Auth Type')
    release_date = fields.Date(string='Release Date')
    importance = fields.Selection(SEL_IMPORTANCE, string='Importance')
    application_status = fields.Selection(SEL_APPLICATION_STATUS, string='Application Status')
    capital_cost = fields.Float(string='Capital Cost')
    operational_cost = fields.Float(string='Operational Cost')


class EaEntityStakeholder(models.Model):
    _name = 'ea.entity.stakeholder'
    _description = 'Stakeholder'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_stakeholder', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_stakeholder', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.stakeholder', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.stakeholder', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.stakeholder', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.stakeholder', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    interest = fields.Selection(SEL_LEVEL5, string='Interest')
    power = fields.Selection(SEL_LEVEL5, string='Power')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityDriver(models.Model):
    _name = 'ea.entity.driver'
    _description = 'Driver / Value'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_driver', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_driver', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.driver', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.driver', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.driver', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.driver', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    driver_goal_ids = fields.Many2many('ea.entity.strategic.goal', 'ea_rel_001', 'b_id', 'a_id', string='Related Goals')
    principle_ids = fields.Many2many('ea.entity.principle', 'ea_rel_007', 'a_id', 'b_id', string='Principles')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityStrategy(models.Model):
    _name = 'ea.entity.strategy'
    _description = 'Strategy'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_strategy', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_strategy', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.strategy', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.strategy', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.strategy', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.strategy', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    vision = fields.Char(string='Vision')
    mission = fields.Char(string='Mission')
    goal_type = fields.Selection(SEL_GOAL_TYPE, string='Goal Type')
    pillars_ids = fields.Many2many('ea.entity.pillar', 'ea_rel_x001', 'rec_id', 'rel_id', string='Pillars')
    strategic_goals_ids = fields.Many2many('ea.entity.strategic.goal', 'ea_rel_x002', 'rec_id', 'rel_id', string='Strategic Goals')
    digital_transformation_goals_ids = fields.Many2many('ea.entity.digital.transformation.goals', 'ea_rel_x003', 'rec_id', 'rel_id', string='Digital Transformation Goals')
    enterprise_architecture_goals_ids = fields.Many2many('ea.entity.ea.objective', 'ea_rel_x004', 'rec_id', 'rel_id', string='Enterprise Architecture Goals')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityStrategicGoal(models.Model):
    _name = 'ea.entity.strategic.goal'
    _description = 'Strategic Goal (2 Levels)'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_goal', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_goal', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.strategic.goal', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.strategic.goal', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.strategic.goal', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.strategic.goal', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    parent_id = fields.Many2one('ea.entity.strategic.goal', string='Parent Goal', index=True, ondelete='restrict')
    child_ids = fields.One2many('ea.entity.strategic.goal', 'parent_id', string='Child Strategic Goals')
    goal_driver_ids = fields.Many2many('ea.entity.driver', 'ea_rel_001', 'a_id', 'b_id', string='Related Drivers')
    pillar_ids = fields.Many2many('ea.entity.pillar', 'ea_rel_002', 'a_id', 'b_id', string='Pillars')
    digital_transformation_goals_ids = fields.Many2many('ea.entity.digital.transformation.goals', 'ea_rel_003', 'a_id', 'b_id', string='Digital Transformation Goals')
    org_structure_objectives_ids = fields.Many2many('ea.entity.ea.objective', 'ea_rel_004', 'a_id', 'b_id', string='Organizational Structure Objectives')
    indicators_ids = fields.Many2many('ea.entity.measure', 'ea_rel_005', 'a_id', 'b_id', string='Indicators')
    initiatives_ids = fields.Many2many('ea.entity.initiatives', 'ea_rel_006', 'a_id', 'b_id', string='Initiatives')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

    @api.constrains('parent_id')
    def _check_parent_recursion(self):
        if self._has_cycle('parent_id'):
            raise ValidationError(_('You cannot create recursive hierarchies.'))

class EaEntityDigitalTransformationGoals(models.Model):
    _name = 'ea.entity.digital.transformation.goals'
    _description = 'Digital Transformation Goals'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_dtgoal', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_dtgoal', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.digital.transformation.goals', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.digital.transformation.goals', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.digital.transformation.goals', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.digital.transformation.goals', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    strategic_objectives_ids = fields.Many2many('ea.entity.strategic.goal', 'ea_rel_003', 'b_id', 'a_id', string='Strategic Objectives')
    org_structure_objectives_ids = fields.Many2many('ea.entity.ea.objective', 'ea_rel_008', 'a_id', 'b_id', string='Organizational Structure Objectives')
    indicators_ids = fields.Many2many('ea.entity.measure', 'ea_rel_009', 'a_id', 'b_id', string='Indicators')
    pillar_ids = fields.Many2many('ea.entity.pillar', 'ea_rel_012', 'b_id', 'a_id', string='Pillars')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityEaObjective(models.Model):
    _name = 'ea.entity.ea.objective'
    _description = 'Objective (3 Levels)'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_objective', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_objective', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.ea.objective', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.ea.objective', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.ea.objective', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.ea.objective', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    strategic_goal_id = fields.Many2one('ea.entity.strategic.goal', string='Strategic Goal')
    measure_ids = fields.One2many('ea.entity.measure', 'objective_id', string='Measures')
    strategic_objectives_ids = fields.Many2many('ea.entity.strategic.goal', 'ea_rel_004', 'b_id', 'a_id', string='Strategic Objectives')
    digital_transformation_goals_ids = fields.Many2many('ea.entity.digital.transformation.goals', 'ea_rel_008', 'b_id', 'a_id', string='Digital Transformation Goals')
    project_ids = fields.Many2many('ea.entity.project', 'ea_rel_010', 'a_id', 'b_id', string='Projects')
    indicators_ids = fields.Many2many('ea.entity.measure', 'ea_rel_011', 'a_id', 'b_id', string='Indicators')
    pillar_ids = fields.Many2many('ea.entity.pillar', 'ea_rel_013', 'b_id', 'a_id', string='Pillars')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityPillar(models.Model):
    _name = 'ea.entity.pillar'
    _description = 'Pillars'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_pillar', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_pillar', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.pillar', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.pillar', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.pillar', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.pillar', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    goal_type = fields.Selection(SEL_GOAL_TYPE, string='Goal Type')
    strategic_goals_ids = fields.Many2many('ea.entity.strategic.goal', 'ea_rel_002', 'b_id', 'a_id', string='Strategic goals')
    digital_transformation_goals_ids = fields.Many2many('ea.entity.digital.transformation.goals', 'ea_rel_012', 'a_id', 'b_id', string='Digital Transformation Goals')
    enterprise_architecture_goals_ids = fields.Many2many('ea.entity.ea.objective', 'ea_rel_013', 'a_id', 'b_id', string='Enterprise Architecture Goals')
    initiatives_ids = fields.Many2many('ea.entity.initiatives', 'ea_rel_014', 'a_id', 'b_id', string='Initiatives')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityMeasure(models.Model):
    _name = 'ea.entity.measure'
    _description = 'Measure (KPI)'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_measure', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_measure', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.measure', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.measure', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.measure', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.measure', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    objective_id = fields.Many2one('ea.entity.ea.objective', string='Objective')
    indicator_type = fields.Selection(SEL_INDICATOR_TYPE, string='Indicator Type')
    strategy_goal_ids = fields.Many2many('ea.entity.strategic.goal', 'ea_rel_005', 'b_id', 'a_id', string='Strategy Goal')
    digital_transformation_goals_ids = fields.Many2many('ea.entity.digital.transformation.goals', 'ea_rel_009', 'b_id', 'a_id', string='Digital Transformation Goals')
    institutional_structure_objectives_ids = fields.Many2many('ea.entity.ea.objective', 'ea_rel_011', 'b_id', 'a_id', string='Institutional Structure Objectives')
    projects_ids = fields.Many2many('ea.entity.project', 'ea_rel_015', 'a_id', 'b_id', string='Projects')
    organization_unit_ids = fields.Many2many('ea.entity.organization.unit', 'ea_rel_016', 'a_id', 'b_id', string='Organization Units')
    service_ids = fields.Many2many('ea.entity.business.service', 'ea_rel_017', 'a_id', 'b_id', string='Business Services')
    procedure_ids = fields.Many2many('ea.entity.process', 'ea_rel_018', 'a_id', 'b_id', string='Procedure')
    initiatives_ids = fields.Many2many('ea.entity.initiatives', 'ea_rel_019', 'a_id', 'b_id', string='Initiatives')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityPrinciple(models.Model):
    _name = 'ea.entity.principle'
    _description = 'Policy / Principle'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_principle', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_principle', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.principle', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.principle', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.principle', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.principle', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    driver_ids = fields.Many2many('ea.entity.driver', 'ea_rel_007', 'b_id', 'a_id', string='Drivers')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityRequirementStrategy(models.Model):
    _name = 'ea.entity.requirement.strategy'
    _description = 'Strategic Requirement'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_req_strategy', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_req_strategy', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.requirement.strategy', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.requirement.strategy', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.requirement.strategy', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.requirement.strategy', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    project_ids = fields.Many2many('ea.entity.project', 'ea_rel_x005', 'rec_id', 'rel_id', string='Projects')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityOrganizationUnit(models.Model):
    _name = 'ea.entity.organization.unit'
    _description = 'Organization Unit'
    _inherit = ['ea.entity.base']
    _parent_store = True
    _rec_name = 'name'

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_org', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_org', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.organization.unit', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.organization.unit', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.organization.unit', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.organization.unit', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    parent_id = fields.Many2one('ea.entity.organization.unit', string='Parent Organization Unit', index=True, ondelete='restrict')
    complete_name = fields.Char(string='Complete Name', compute='_compute_complete_name', recursive=True, store=True, index=True)
    parent_path = fields.Char(string='Parent Path', index=True)
    data_entity_ids = fields.One2many('ea.entity.data.entity', 'organization_unit_id', string='Data Entity')
    indicators_ids = fields.Many2many('ea.entity.measure', 'ea_rel_016', 'b_id', 'a_id', string='Indicators')
    projects_ids = fields.Many2many('ea.entity.project', 'ea_rel_020', 'a_id', 'b_id', string='Projects')
    business_capability_ids = fields.Many2many('ea.entity.business.capability', 'ea_rel_021', 'a_id', 'b_id', string='Business Capability')
    initiatives_ids = fields.Many2many('ea.entity.initiatives', 'ea_rel_022', 'a_id', 'b_id', string='Initiatives')
    product_ids = fields.Many2many('ea.entity.product', 'ea_rel_023', 'a_id', 'b_id', string='Products')
    business_service_ids = fields.Many2many('ea.entity.business.service', 'ea_rel_024', 'a_id', 'b_id', string='Business Services')
    procedure_ids = fields.Many2many('ea.entity.process', 'ea_rel_025', 'a_id', 'b_id', string='Procedures')
    policy_ids = fields.Many2many('ea.entity.politics', 'ea_rel_026', 'a_id', 'b_id', string='Policy')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

    @api.constrains('parent_id')
    def _check_parent_recursion(self):
        if self._has_cycle('parent_id'):
            raise ValidationError(_('You cannot create recursive hierarchies.'))

    @api.depends('name', 'parent_id.complete_name')
    def _compute_complete_name(self):
        for rec in self:
            rec.complete_name = '%s / %s' % (rec.parent_id.complete_name, rec.name) if rec.parent_id else rec.name

class EaEntityBusinessCapability(models.Model):
    _name = 'ea.entity.business.capability'
    _description = 'Business Capability'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_cap', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_cap', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.business.capability', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.business.capability', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.business.capability', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.business.capability', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    parent_id = fields.Many2one('ea.entity.business.capability', string='Parent Business Capability', index=True, ondelete='restrict')
    capacity_classification = fields.Selection(SEL_CAPACITY_CLASSIFICATION, string='Capacity Classification')
    supporting_business_capabilities_types = fields.Selection(SEL_SUPPORTING_TYPES, string='Supporting Business Capabilities Types')
    capability_maturity = fields.Selection(SEL_MATURITY3, string='Capability Maturity')
    organization_unit_ids = fields.Many2many('ea.entity.organization.unit', 'ea_rel_021', 'b_id', 'a_id', string='Organization Units')
    business_service_ids = fields.Many2many('ea.entity.business.service', 'ea_rel_027', 'a_id', 'b_id', string='Business Services')
    process_group_ids = fields.Many2many('ea.entity.process.group', 'ea_rel_028', 'a_id', 'b_id', string='Process Group')
    policy_ids = fields.Many2many('ea.entity.politics', 'ea_rel_029', 'a_id', 'b_id', string='Policy')
    data_entity_ids = fields.Many2many('ea.entity.data.entity', 'ea_rel_030', 'a_id', 'b_id', string='Data Entity')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

    @api.constrains('parent_id')
    def _check_parent_recursion(self):
        if self._has_cycle('parent_id'):
            raise ValidationError(_('You cannot create recursive hierarchies.'))

class EaEntityBusinessService(models.Model):
    _name = 'ea.entity.business.service'
    _description = 'Business Service'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_service', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_service', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.business.service', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.business.service', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.business.service', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.business.service', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    parent_id = fields.Many2one('ea.entity.business.service', string='Parent Business Service', index=True, ondelete='restrict')
    child_ids = fields.One2many('ea.entity.business.service', 'parent_id', string='Child Strategic Business Services')
    service_number = fields.Char(string='Service Number')
    service_type = fields.Selection(SEL_SERVICE_TYPE, string='Service Type')
    service_classification = fields.Selection(SEL_SERVICE_CLASSIFICATION, string='Service Classification')
    business_service_classification = fields.Selection(SEL_BUSINESS_SERVICE_CLASSIFICATION, string='Business Service Classification')
    maturity_level = fields.Selection(SEL_MATURITY_LEVEL, string='Maturity Level')
    automation_level = fields.Selection(SEL_SERVICE_AUTOMATION, string='Automation Level')
    type_according_beneficiary = fields.Selection(SEL_TYPE_ACCORDING_BENEFICIARY, string='Type of service according to the beneficiary')
    geographical_coverage = fields.Selection(SEL_GEOGRAPHICAL_COVERAGE, string='Geographical coverage')
    beneficiaries_number = fields.Selection(SEL_BENEFICIARIES_NUMBER, string='Number of beneficiaries')
    repeated_use_for_one_beneficiary = fields.Selection(SEL_REPEATED_USE, string='Repeated use for one beneficiary')
    service_delivery_unit = fields.Selection(SEL_TIME_UNIT, string='Service Delivery Unit')
    service_delivery_time = fields.Integer(string='Service Delivery Time')
    service_output = fields.Char(string='Service Output')
    service_application_steps = fields.Html(string='Service Application Steps')
    service_inputs = fields.Html(string='Service Inputs')
    application_id = fields.Many2one('ea.entity.application', string='Application')
    indicators_ids = fields.Many2many('ea.entity.measure', 'ea_rel_017', 'b_id', 'a_id', string='Indicators')
    organization_ids = fields.Many2many('ea.entity.organization.unit', 'ea_rel_024', 'b_id', 'a_id', string='Organizational Units')
    business_capability_ids = fields.Many2many('ea.entity.business.capability', 'ea_rel_027', 'b_id', 'a_id', string='Capabilities')
    customer_ids = fields.Many2many('ea.entity.customer', 'ea_rel_031', 'a_id', 'b_id', string='Customers')
    channel_ids = fields.Many2many('ea.entity.channel', 'ea_rel_032', 'a_id', 'b_id', string='Channels')
    application_ids = fields.Many2many('ea.entity.application', 'ea_rel_033', 'a_id', 'b_id', string='Applications')
    process_ids = fields.Many2many('ea.entity.process', 'ea_rel_034', 'a_id', 'b_id', string='Processes')
    product_ids = fields.Many2many('ea.entity.product', 'ea_rel_035', 'a_id', 'b_id', string='Products')
    models_ids = fields.Many2many('ea.entity.models', 'ea_rel_036', 'a_id', 'b_id', string='Models')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

    @api.constrains('parent_id')
    def _check_parent_recursion(self):
        if self._has_cycle('parent_id'):
            raise ValidationError(_('You cannot create recursive hierarchies.'))

class EaEntityProcess(models.Model):
    _name = 'ea.entity.process'
    _description = 'Process'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_process', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_process', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.process', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.process', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.process', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.process', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    procedure_classification = fields.Selection(SEL_PROCEDURE_CLASSIFICATION, string='Procedure Classification')
    automation_level = fields.Selection(SEL_PROCESS_AUTOMATION, string='Automation Level')
    beneficiary_id = fields.Many2one('ea.entity.customer', string='Beneficiary')
    implement_procedure_days_unit = fields.Selection(SEL_TIME_UNIT, string='Implement Procedure Days Unit')
    implement_procedure_days_number = fields.Integer(string='Implement Procedure Days Number')
    procedure_inputs = fields.Html(string='Procedure Inputs')
    procedure_outputs = fields.Html(string='Procedure Outputs')
    implement_procedure_steps = fields.Html(string='Implement Procedure Steps')
    launch_event = fields.Html(string='Launch Event')
    work_rules = fields.Html(string='Work Rules')
    indicators_ids = fields.Many2many('ea.entity.measure', 'ea_rel_018', 'b_id', 'a_id', string='Indicators')
    organization_unit_ids = fields.Many2many('ea.entity.organization.unit', 'ea_rel_025', 'b_id', 'a_id', string='Organization Units')
    service_ids = fields.Many2many('ea.entity.business.service', 'ea_rel_034', 'b_id', 'a_id', string='Services')
    role_ids = fields.Many2many('ea.entity.role', 'ea_rel_037', 'a_id', 'b_id', string='Roles')
    application_ids = fields.Many2many('ea.entity.application', 'ea_rel_038', 'a_id', 'b_id', string='Applications')
    process_group_ids = fields.Many2many('ea.entity.process.group', 'ea_rel_039', 'a_id', 'b_id', string='Process Group')
    product_ids = fields.Many2many('ea.entity.product', 'ea_rel_040', 'a_id', 'b_id', string='Products')
    models_ids = fields.Many2many('ea.entity.models', 'ea_rel_041', 'a_id', 'b_id', string='Models')
    policy_ids = fields.Many2many('ea.entity.politics', 'ea_rel_042', 'a_id', 'b_id', string='Policy')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityRole(models.Model):
    _name = 'ea.entity.role'
    _description = 'Role'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_role', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_role', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.role', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.role', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.role', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.role', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    process_ids = fields.Many2many('ea.entity.process', 'ea_rel_037', 'b_id', 'a_id', string='Processes')
    actor_ids = fields.Many2many('ea.entity.actor', 'ea_rel_043', 'a_id', 'b_id', string='Actors')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityActor(models.Model):
    _name = 'ea.entity.actor'
    _description = 'Actor'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_actor', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_actor', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.actor', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.actor', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.actor', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.actor', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    role_ids = fields.Many2many('ea.entity.role', 'ea_rel_043', 'b_id', 'a_id', string='Roles')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityProcessGroup(models.Model):
    _name = 'ea.entity.process.group'
    _description = 'Process Group'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_pgroup', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_pgroup', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.process.group', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.process.group', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.process.group', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.process.group', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    process_group_type = fields.Selection(SEL_PROCESS_GROUP_TYPE, string='Process Group Type')
    business_capability_ids = fields.Many2many('ea.entity.business.capability', 'ea_rel_028', 'b_id', 'a_id', string='Business Capability')
    process_ids = fields.Many2many('ea.entity.process', 'ea_rel_039', 'b_id', 'a_id', string='Process')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityProduct(models.Model):
    _name = 'ea.entity.product'
    _description = 'Products'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_product', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_product', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.product', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.product', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.product', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.product', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    organization_ids = fields.Many2many('ea.entity.organization.unit', 'ea_rel_023', 'b_id', 'a_id', string='Organizations')
    business_service_ids = fields.Many2many('ea.entity.business.service', 'ea_rel_035', 'b_id', 'a_id', string='Business Services')
    process_ids = fields.Many2many('ea.entity.process', 'ea_rel_040', 'b_id', 'a_id', string='Process')
    customer_ids = fields.Many2many('ea.entity.customer', 'ea_rel_045', 'a_id', 'b_id', string='Customers')
    application_ids = fields.Many2many('ea.entity.application', 'ea_rel_046', 'a_id', 'b_id', string='Applications')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityModels(models.Model):
    _name = 'ea.entity.models'
    _description = 'Models'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_models', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_models', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.models', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.models', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.models', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.models', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    model_type = fields.Selection(SEL_MODEL_TYPE, string='Model Type')
    data_entity_ids = fields.One2many('ea.entity.data.entity', 'models_id', string='Data Entity')
    business_service_ids = fields.Many2many('ea.entity.business.service', 'ea_rel_036', 'b_id', 'a_id', string='Business Services')
    procedure_ids = fields.Many2many('ea.entity.process', 'ea_rel_041', 'b_id', 'a_id', string='Procedures')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityPolitics(models.Model):
    _name = 'ea.entity.politics'
    _description = 'Politics'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_politics', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_politics', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.politics', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.politics', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.politics', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.politics', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    policy_type = fields.Selection(SEL_POLICY_TYPE, string='Policy Type')
    policy_scope = fields.Char(string='Policy Scope')
    policy_status = fields.Selection(SEL_POLICY_STATUS, string='Policy Status')
    policy_clauses = fields.Char(string='Policy Clauses')
    organization_unit_ids = fields.Many2many('ea.entity.organization.unit', 'ea_rel_026', 'b_id', 'a_id', string='Organization Units')
    business_capabilities_ids = fields.Many2many('ea.entity.business.capability', 'ea_rel_029', 'b_id', 'a_id', string='Business Capabilities')
    procedure_ids = fields.Many2many('ea.entity.process', 'ea_rel_042', 'b_id', 'a_id', string='Procedures')
    data_entity_ids = fields.Many2many('ea.entity.data.entity', 'ea_rel_044', 'a_id', 'b_id', string='Data Entity')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityValueChain(models.Model):
    _name = 'ea.entity.value.chain'
    _description = 'Value Chain'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_vchain', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_vchain', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.value.chain', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.value.chain', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.value.chain', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.value.chain', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    global_value_proposition = fields.Char(string='Global Value Proposition')
    supportive_activities_ids = fields.One2many('ea.entity.value.chain.activities', 'chain_id', string='Supportive Activities', domain=[('activity_type', '=', 'supportive_activities')])
    core_activities_ids = fields.One2many('ea.entity.value.chain.activities', 'chain_id', string='Core Activities', domain=[('activity_type', '=', 'core_activities')])
    managerial_activities_ids = fields.One2many('ea.entity.value.chain.activities', 'chain_id', string='Managerial Activities', domain=[('activity_type', '=', 'managerial_activities')])

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityValueStream(models.Model):
    _name = 'ea.entity.value.stream'
    _description = 'Value Stream'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_vstream', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_vstream', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.value.stream', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.value.stream', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.value.stream', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.value.stream', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    parent_activity_id = fields.Many2one('ea.entity.value.chain.activities', string='Parent Activity')
    value_stream_stages_ids = fields.One2many('ea.entity.value.stream.stages', 'value_stream_id', string='Value Stream Stages')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityRequirementBusiness(models.Model):
    _name = 'ea.entity.requirement.business'
    _description = 'Business Requirement'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_req_business', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_req_business', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.requirement.business', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.requirement.business', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.requirement.business', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.requirement.business', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    project_ids = fields.Many2many('ea.entity.project', 'ea_rel_x006', 'rec_id', 'rel_id', string='Projects')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityStep(models.Model):
    _name = 'ea.entity.step'
    _description = 'Step'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_step', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_step', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.step', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.step', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.step', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.step', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    sub_stage_id = fields.Many2one('ea.entity.stage', string='Sub Stage')
    journey_gap_ids = fields.One2many('ea.entity.journey.gap', 'step_id', string='Journey Gaps')
    channel_ids = fields.Many2many('ea.entity.channel', 'ea_rel_049', 'a_id', 'b_id', string='Channels')
    journey_ids = fields.Many2many('ea.entity.journey', 'ea_rel_050', 'a_id', 'b_id', string='Journey')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityStage(models.Model):
    _name = 'ea.entity.stage'
    _description = 'Stage'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_stage', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_stage', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.stage', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.stage', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.stage', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.stage', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    main_stage = fields.Selection(SEL_MAIN_STAGE, string='Main Stage')
    step_ids = fields.One2many('ea.entity.step', 'sub_stage_id', string='Steps')
    journey_ids = fields.Many2many('ea.entity.journey', 'ea_rel_051', 'a_id', 'b_id', string='Journey')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityJourney(models.Model):
    _name = 'ea.entity.journey'
    _description = 'Beneficiary Journey'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_journey', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_journey', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.journey', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.journey', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.journey', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.journey', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    main_stage = fields.Selection(SEL_MAIN_STAGE, string='Main Stage')
    journey_gap_ids = fields.One2many('ea.entity.journey.gap', 'journey_id', string='Journey Gaps')
    beneficiary_ids = fields.Many2many('ea.entity.customer', 'ea_rel_048', 'b_id', 'a_id', string='Beneficiaries')
    step_ids = fields.Many2many('ea.entity.step', 'ea_rel_050', 'b_id', 'a_id', string='Steps')
    stage_ids = fields.Many2many('ea.entity.stage', 'ea_rel_051', 'b_id', 'a_id', string='Sub Stage')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityPersona(models.Model):
    _name = 'ea.entity.persona'
    _description = 'Persona'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_persona', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_persona', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.persona', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.persona', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.persona', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.persona', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    customer_ids = fields.One2many('ea.entity.customer', 'persona_id', string='Customers')
    nationality = fields.Selection(SEL_NATIONALITY, string='Nationality')
    gender = fields.Selection(SEL_GENDER, string='Gender')
    geographical_location = fields.Selection(SEL_GEOGRAPHICAL_LOCATION, string='Geographical Location')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityCustomer(models.Model):
    _name = 'ea.entity.customer'
    _description = 'Beneficiary'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_customer', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_customer', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.customer', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.customer', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.customer', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.customer', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    beneficiary_type = fields.Selection(SEL_BENEFICIARY_TYPE, string='Beneficiary Type')
    persona_id = fields.Many2one('ea.entity.persona', string='Persona')
    entities_id = fields.Many2one('ea.entity.organization.unit', string='Entities')
    service_ids = fields.Many2many('ea.entity.business.service', 'ea_rel_031', 'b_id', 'a_id', string='Services')
    product_ids = fields.Many2many('ea.entity.product', 'ea_rel_045', 'b_id', 'a_id', string='Customers')
    channel_ids = fields.Many2many('ea.entity.channel', 'ea_rel_047', 'a_id', 'b_id', string='Channels')
    journey_ids = fields.Many2many('ea.entity.journey', 'ea_rel_048', 'a_id', 'b_id', string='Beneficiary journeys')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityBeneficiaryExperienceRequirements(models.Model):
    _name = 'ea.entity.beneficiary.experience.requirements'
    _description = 'Beneficiary Experience Requirement'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_req_bx', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_req_bx', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.beneficiary.experience.requirements', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.beneficiary.experience.requirements', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.beneficiary.experience.requirements', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.beneficiary.experience.requirements', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    project_ids = fields.Many2many('ea.entity.project', 'ea_rel_x007', 'rec_id', 'rel_id', string='Projects')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityApplication(models.Model):
    _name = 'ea.entity.application'
    _description = 'Application (IS) (2 Levels)'
    _inherit = ['ea.entity.base', 'ea.entity.application.info']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_app', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_app', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.application', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.application', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.application', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.application', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    parent_id = fields.Many2one('ea.entity.application', string='Main Application', index=True, ondelete='restrict')
    application_ui_ids = fields.One2many('ea.entity.application.ui', 'parent_id', string='Application User Interfaces')
    application_component_ids = fields.One2many('ea.entity.application.component', 'parent_id', string='Application Components')
    introduction_method_other = fields.Char(string='Introduction Method')
    development_year = fields.Date(string='Development Year')
    development_tool_ids = fields.One2many('ea.entity.application.tool', 'application_id', string='Development Language')
    entity_project_id = fields.Many2one('ea.entity.project', string='IT Project')
    data_element_ids = fields.Many2many('ea.entity.data.element', 'ea_rel_x008', 'rec_id', 'rel_id', string='Data Elements')
    server_ids = fields.Many2many('ea.entity.hardware', 'ea_rel_x009', 'rec_id', 'rel_id', string='Server')
    database_ids = fields.Many2many('ea.entity.data.vault', 'ea_rel_x010', 'rec_id', 'rel_id', string='Database')
    introduction_method = fields.Selection(SEL_INTRODUCTION_METHOD, string='Introduction method')
    purpose = fields.Char(string='Purpose')
    application_domain = fields.Selection(SEL_APPLICATION_DOMAIN, string='Application Domain')
    application_user_interface = fields.Selection(SEL_APPLICATION_USER_INTERFACE, string='Application User Interface')
    type_service = fields.Selection(SEL_TYPE_SERVICE, string='Type of Service Delivered')
    related_law = fields.Char(string='Related Law')
    currency_id = fields.Many2one('res.currency', string='Currency', required=True, ondelete='cascade', default=lambda self: self.env.company.currency_id)
    total_development_cost = fields.Monetary(string='Total Development Cost', currency_field='currency_id')
    annual_maintenance_cost = fields.Monetary(string='Annual Maintenance Cost', currency_field='currency_id')
    cloud_plan = fields.Selection(SEL_CLOUD_PLAN, string='Cloud Plan')
    the_class = fields.Selection(SEL_THE_CLASS, string='The Class')
    beneficiary = fields.Char(string='Beneficiary')
    users_number = fields.Char(string='Number of users')
    app_owner_id = fields.Many2one('ea.entity.organization.unit', string='App Owner')
    development_type = fields.Selection(SEL_DEVELOPMENT_TYPE, string='Type of development')
    source_type = fields.Selection(SEL_SOURCE_TYPE, string='Source Type')
    contractor_id = fields.Many2one('ea.cybersecurity.vendor', string='Contractor')
    app_link = fields.Char(string='App Link')
    auth_type = fields.Char(string='Auth Type')
    release_date = fields.Date(string='Release Date')
    importance = fields.Selection(SEL_IMPORTANCE, string='Importance')
    application_status = fields.Selection(SEL_APPLICATION_STATUS, string='Application Status')
    capital_cost = fields.Float(string='Capital Cost')
    operational_cost = fields.Float(string='Operational Cost')
    service_ids = fields.Many2many('ea.entity.business.service', 'ea_rel_033', 'b_id', 'a_id', string='Services')
    procedure_ids = fields.Many2many('ea.entity.process', 'ea_rel_038', 'b_id', 'a_id', string='Procedures')
    product_ids = fields.Many2many('ea.entity.product', 'ea_rel_046', 'b_id', 'a_id', string='Products')
    technology_component_ids = fields.Many2many('ea.entity.technology.component', 'ea_rel_052', 'a_id', 'b_id', string='Technology Components')
    data_entity_ids = fields.Many2many('ea.entity.data.entity', 'ea_rel_053', 'a_id', 'b_id', string='Data Entity')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

    @api.constrains('parent_id')
    def _check_parent_recursion(self):
        if self._has_cycle('parent_id'):
            raise ValidationError(_('You cannot create recursive hierarchies.'))

class EaEntityApplicationUi(models.Model):
    _name = 'ea.entity.application.ui'
    _description = 'Application User Interface'
    _inherit = ['ea.entity.base', 'ea.entity.application.info']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_app_ui', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_app_ui', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.application.ui', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.application.ui', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.application.ui', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.application.ui', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    parent_id = fields.Many2one('ea.entity.application', string='Main Application', required=True, ondelete='cascade')
    application_id = fields.Many2one('ea.entity.application', string='Application')
    introduction_method = fields.Selection(SEL_INTRODUCTION_METHOD, string='Introduction method')
    purpose = fields.Char(string='Purpose')
    application_domain = fields.Selection(SEL_APPLICATION_DOMAIN, string='Application Domain')
    application_user_interface = fields.Selection(SEL_APPLICATION_USER_INTERFACE, string='Application User Interface')
    type_service = fields.Selection(SEL_TYPE_SERVICE, string='Type of Service Delivered')
    related_law = fields.Char(string='Related Law')
    currency_id = fields.Many2one('res.currency', string='Currency', required=True, ondelete='cascade', default=lambda self: self.env.company.currency_id)
    total_development_cost = fields.Monetary(string='Total Development Cost', currency_field='currency_id')
    annual_maintenance_cost = fields.Monetary(string='Annual Maintenance Cost', currency_field='currency_id')
    cloud_plan = fields.Selection(SEL_CLOUD_PLAN, string='Cloud Plan')
    the_class = fields.Selection(SEL_THE_CLASS, string='The Class')
    beneficiary = fields.Char(string='Beneficiary')
    users_number = fields.Char(string='Number of users')
    app_owner_id = fields.Many2one('ea.entity.organization.unit', string='App Owner')
    development_type = fields.Selection(SEL_DEVELOPMENT_TYPE, string='Type of development')
    source_type = fields.Selection(SEL_SOURCE_TYPE, string='Source Type')
    contractor_id = fields.Many2one('ea.cybersecurity.vendor', string='Contractor')
    app_link = fields.Char(string='App Link')
    auth_type = fields.Char(string='Auth Type')
    release_date = fields.Date(string='Release Date')
    importance = fields.Selection(SEL_IMPORTANCE, string='Importance')
    application_status = fields.Selection(SEL_APPLICATION_STATUS, string='Application Status')
    capital_cost = fields.Float(string='Capital Cost')
    operational_cost = fields.Float(string='Operational Cost')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityApplicationComponent(models.Model):
    _name = 'ea.entity.application.component'
    _description = 'Application Component'
    _inherit = ['ea.entity.base', 'ea.entity.application.info']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_app_comp', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_app_comp', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.application.component', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.application.component', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.application.component', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.application.component', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    parent_id = fields.Many2one('ea.entity.application', string='Main Application', required=True, ondelete='cascade')
    application_id = fields.Many2one('ea.entity.application', string='Application')
    introduction_method_other = fields.Char(string='Introduction Method')
    development_year = fields.Date(string='Development Year')
    introduction_method = fields.Selection(SEL_INTRODUCTION_METHOD, string='Introduction method')
    purpose = fields.Char(string='Purpose')
    application_domain = fields.Selection(SEL_APPLICATION_DOMAIN, string='Application Domain')
    application_user_interface = fields.Selection(SEL_APPLICATION_USER_INTERFACE, string='Application User Interface')
    type_service = fields.Selection(SEL_TYPE_SERVICE, string='Type of Service Delivered')
    related_law = fields.Char(string='Related Law')
    currency_id = fields.Many2one('res.currency', string='Currency', required=True, ondelete='cascade', default=lambda self: self.env.company.currency_id)
    total_development_cost = fields.Monetary(string='Total Development Cost', currency_field='currency_id')
    annual_maintenance_cost = fields.Monetary(string='Annual Maintenance Cost', currency_field='currency_id')
    cloud_plan = fields.Selection(SEL_CLOUD_PLAN, string='Cloud Plan')
    the_class = fields.Selection(SEL_THE_CLASS, string='The Class')
    beneficiary = fields.Char(string='Beneficiary')
    users_number = fields.Char(string='Number of users')
    app_owner_id = fields.Many2one('ea.entity.organization.unit', string='App Owner')
    development_type = fields.Selection(SEL_DEVELOPMENT_TYPE, string='Type of development')
    source_type = fields.Selection(SEL_SOURCE_TYPE, string='Source Type')
    contractor_id = fields.Many2one('ea.cybersecurity.vendor', string='Contractor')
    app_link = fields.Char(string='App Link')
    auth_type = fields.Char(string='Auth Type')
    release_date = fields.Date(string='Release Date')
    importance = fields.Selection(SEL_IMPORTANCE, string='Importance')
    application_status = fields.Selection(SEL_APPLICATION_STATUS, string='Application Status')
    capital_cost = fields.Float(string='Capital Cost')
    operational_cost = fields.Float(string='Operational Cost')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityTechnicalIntegrationInterface(models.Model):
    _name = 'ea.entity.technical.integration.interface'
    _description = 'Technical Integration Interface'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_tii', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_tii', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.technical.integration.interface', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.technical.integration.interface', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.technical.integration.interface', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.technical.integration.interface', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    consumer_id = fields.Many2one('ea.entity.application', string='Consumer')
    producer_id = fields.Many2one('ea.entity.application', string='Producer')
    how_to_connect = fields.Selection(SEL_HOW_TO_CONNECT, string='How To Connect')
    connection_type = fields.Selection(SEL_CONNECTION_TYPE, string='Connection Type')
    link_range = fields.Selection(SEL_LINK_RANGE, string='Link Range')
    data_entity_ids = fields.Many2many('ea.entity.data.entity', 'ea_rel_054', 'a_id', 'b_id', string='Data Entity')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityRequirementApplication(models.Model):
    _name = 'ea.entity.requirement.application'
    _description = 'Application Requirement'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_req_app', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_req_app', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.requirement.application', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.requirement.application', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.requirement.application', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.requirement.application', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    project_ids = fields.Many2many('ea.entity.project', 'ea_rel_x011', 'rec_id', 'rel_id', string='Projects')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityDataEntity(models.Model):
    _name = 'ea.entity.data.entity'
    _description = 'Data Entity'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_dentity', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_dentity', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.data.entity', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.data.entity', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.data.entity', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.data.entity', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    identifier = fields.Char(string='Identifier')
    english_name = fields.Char(string='Name In English')
    data_classification = fields.Selection(SEL_DATA_CLASSIFICATION, string='Data Classification')
    organization_unit_id = fields.Many2one('ea.entity.organization.unit', string='Organization Unit')
    models_id = fields.Many2one('ea.entity.models', string='Template')
    data_attributes_ids = fields.One2many('ea.entity.data.attribute', 'data_entity_id', string='Data Attributes')
    business_capability_ids = fields.Many2many('ea.entity.business.capability', 'ea_rel_030', 'b_id', 'a_id', string='Business Capability')
    policy_ids = fields.Many2many('ea.entity.politics', 'ea_rel_044', 'b_id', 'a_id', string='Policy')
    application_mapping_ids = fields.Many2many('ea.entity.application', 'ea_rel_053', 'b_id', 'a_id', string='Application Mapping')
    technical_integration_interface_ids = fields.Many2many('ea.entity.technical.integration.interface', 'ea_rel_054', 'b_id', 'a_id', string='Technical Integration Interface')
    data_vault_ids = fields.Many2many('ea.entity.data.vault', 'ea_rel_055', 'a_id', 'b_id', string='Data Vault')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityDataVault(models.Model):
    _name = 'ea.entity.data.vault'
    _description = 'Data Vault'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_vault', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_vault', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.data.vault', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.data.vault', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.data.vault', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.data.vault', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    server_ids = fields.Many2many('ea.entity.hardware', 'ea_rel_x012', 'rec_id', 'rel_id', string='Server')
    data_entity_ids = fields.Many2many('ea.entity.data.entity', 'ea_rel_055', 'b_id', 'a_id', string='Data Entity')
    security_devices_ids = fields.Many2many('ea.cybersecurity.security.apparatus', 'ea_rel_056', 'a_id', 'b_id', string='Security Devices')
    security_software_ids = fields.Many2many('ea.cybersecurity.security.software', 'ea_rel_057', 'a_id', 'b_id', string='Security Software')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityDataAttribute(models.Model):
    _name = 'ea.entity.data.attribute'
    _description = 'Data Attribute'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_dattr', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_dattr', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.data.attribute', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.data.attribute', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.data.attribute', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.data.attribute', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    attribute_name_english = fields.Char(string='Attribute Name - English')
    description_english = fields.Text(string='Description English')
    data_classification = fields.Selection(SEL_DATA_CLASSIFICATION, string='Data Classification')
    data_format = fields.Selection(SEL_DATA_FORMAT, string='Data Format')
    data_entity_id = fields.Many2one('ea.entity.data.entity', string='Data Entity')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityRequirementData(models.Model):
    _name = 'ea.entity.requirement.data'
    _description = 'Data Requirement'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_req_data', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_req_data', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.requirement.data', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.requirement.data', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.requirement.data', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.requirement.data', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    project_ids = fields.Many2many('ea.entity.project', 'ea_rel_x013', 'rec_id', 'rel_id', string='Projects')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityTechnologyService(models.Model):
    _name = 'ea.entity.technology.service'
    _description = 'Technology Service (2 Levels)'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_tservice', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_tservice', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.technology.service', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.technology.service', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.technology.service', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.technology.service', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    parent_id = fields.Many2one('ea.entity.technology.service', string='Parent Technology Service', index=True, ondelete='restrict')
    technology_component_ids = fields.Many2many('ea.entity.technology.component', 'ea_rel_058', 'a_id', 'b_id', string='Technology Components')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

    @api.constrains('parent_id')
    def _check_parent_recursion(self):
        if self._has_cycle('parent_id'):
            raise ValidationError(_('You cannot create recursive hierarchies.'))

class EaEntityTechnologyComponent(models.Model):
    _name = 'ea.entity.technology.component'
    _description = 'Technology Component'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_tcomp', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_tcomp', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.technology.component', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.technology.component', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.technology.component', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.technology.component', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    application_ids = fields.Many2many('ea.entity.application', 'ea_rel_052', 'b_id', 'a_id', string='Applications')
    technology_service_ids = fields.Many2many('ea.entity.technology.service', 'ea_rel_058', 'b_id', 'a_id', string='Technology Services')
    hardware_ids = fields.Many2many('ea.entity.hardware', 'ea_rel_059', 'a_id', 'b_id', string='Hardware')
    software_ids = fields.Many2many('ea.entity.software', 'ea_rel_060', 'a_id', 'b_id', string='Software')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityHardware(models.Model):
    _name = 'ea.entity.hardware'
    _description = 'Hardware'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_hardware', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_hardware', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.hardware', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.hardware', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.hardware', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.hardware', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    hardware_type = fields.Selection(SEL_HARDWARE_TYPE, string='Type')
    hardware_other_types = fields.Char(string='Other Types')
    hardware_detailed_type_server = fields.Selection(SEL_HW_DETAIL_SERVER, string='Hardware Detailed Type')
    hardware_detailed_type_storage = fields.Selection(SEL_HW_DETAIL_STORAGE, string='Detailed Type Storage')
    hardware_detailed_type_security = fields.Selection(SEL_HW_DETAIL_SECURITY, string='Detailed Type Security')
    hardware_detailed_type_backup = fields.Selection(SEL_HW_DETAIL_BACKUP, string='Detailed Type Backup')
    hardware_detailed_type_other = fields.Selection(SEL_HW_DETAIL_OTHER, string='Detailed Type Other')
    vendor = fields.Selection(SEL_HW_VENDOR, string='Vendor')
    model_name = fields.Char(string='Model name')
    os_name = fields.Selection(SEL_OS_NAME, string='OS Name')
    os_name_other = fields.Char(string='Other OS Names')
    os_introduction_year = fields.Date(string='OS Introduction Year')
    business_severity = fields.Selection(SEL_BUSINESS_SEVERITY, string='Business Severity')
    currency_id = fields.Many2one('res.currency', string='Currency', required=True, ondelete='cascade', default=lambda self: self.env.company.currency_id)
    total_cost = fields.Monetary(string='Total Cost', currency_field='currency_id')
    annual_maintenance_cost = fields.Monetary(string='Annual Maintenance Cost', currency_field='currency_id')
    technology_component_ids = fields.Many2many('ea.entity.technology.component', 'ea_rel_059', 'b_id', 'a_id', string='Technology Components')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntitySoftware(models.Model):
    _name = 'ea.entity.software'
    _description = 'Software'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_software', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_software', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.software', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.software', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.software', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.software', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    software_type = fields.Selection(SEL_SOFTWARE_TYPE, string='Software Type')
    software_type_other = fields.Char(string='Software Type Names')
    software_vendor = fields.Selection(SEL_SOFTWARE_VENDOR, string='Software Vendor')
    introduction_year = fields.Date(string='Introduction Year')
    currency_id = fields.Many2one('res.currency', string='Currency', required=True, ondelete='cascade', default=lambda self: self.env.company.currency_id)
    total_cost = fields.Monetary(string='Total Cost', currency_field='currency_id')
    annual_maintenance_cost = fields.Monetary(string='Annual Maintenance Cost', currency_field='currency_id')
    license_policy = fields.Selection(SEL_LICENSE_POLICY, string='License Policy')
    license_policy_other = fields.Char(string='License Policy Other Name')
    license_policy_number = fields.Integer(string='License Policy Number')
    technology_component_ids = fields.Many2many('ea.entity.technology.component', 'ea_rel_060', 'b_id', 'a_id', string='Technology Components')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityRequirementTechnology(models.Model):
    _name = 'ea.entity.requirement.technology'
    _description = 'Technology Requirement'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_req_tech', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_req_tech', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.requirement.technology', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.requirement.technology', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.requirement.technology', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.requirement.technology', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    project_ids = fields.Many2many('ea.entity.project', 'ea_rel_x014', 'rec_id', 'rel_id', string='Projects')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaCybersecuritySecurityApparatus(models.Model):
    _name = 'ea.cybersecurity.security.apparatus'
    _description = 'Security Hardware'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_sec_hw', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_sec_hw', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.cybersecurity.security.apparatus', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.cybersecurity.security.apparatus', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.cybersecurity.security.apparatus', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.cybersecurity.security.apparatus', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    currency_id = fields.Many2one('res.currency', string='Currency', required=True, ondelete='cascade', default=lambda self: self.env.company.currency_id)
    capital_cost = fields.Float(string='Capital Cost')
    operational_cost = fields.Float(string='Operational Cost')
    org_unit_id = fields.Many2one('ea.entity.organization.unit', string='Org Unit')
    application_mapping_ids = fields.Many2many('ea.entity.application', 'ea_rel_x015', 'rec_id', 'rel_id', string='Application Mapping')
    vendor_id = fields.Many2one('ea.cybersecurity.vendor', string='Service Provider')
    data_vault_ids = fields.Many2many('ea.entity.data.vault', 'ea_rel_056', 'b_id', 'a_id', string='Data Vault')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaCybersecuritySecuritySoftware(models.Model):
    _name = 'ea.cybersecurity.security.software'
    _description = 'Security Software'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_sec_sw', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_sec_sw', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.cybersecurity.security.software', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.cybersecurity.security.software', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.cybersecurity.security.software', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.cybersecurity.security.software', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    currency_id = fields.Many2one('res.currency', string='Currency', required=True, ondelete='cascade', default=lambda self: self.env.company.currency_id)
    capital_cost = fields.Float(string='Capital Cost')
    operational_cost = fields.Float(string='Operational Cost')
    org_unit_id = fields.Many2one('ea.entity.organization.unit', string='Org Unit')
    application_mapping_ids = fields.Many2many('ea.entity.application', 'ea_rel_x016', 'rec_id', 'rel_id', string='Application Mapping')
    supplier_id = fields.Many2one('ea.cybersecurity.vendor', string='Service Provider')
    data_vault_ids = fields.Many2many('ea.entity.data.vault', 'ea_rel_057', 'b_id', 'a_id', string='Data Vault')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaCybersecuritySecurityService(models.Model):
    _name = 'ea.cybersecurity.security.service'
    _description = 'Security Service'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_sec_svc', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_sec_svc', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.cybersecurity.security.service', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.cybersecurity.security.service', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.cybersecurity.security.service', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.cybersecurity.security.service', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    currency_id = fields.Many2one('res.currency', string='Currency', required=True, ondelete='cascade', default=lambda self: self.env.company.currency_id)
    capital_cost = fields.Float(string='Capital Cost')
    operational_cost = fields.Float(string='Operational Cost')
    org_unit_id = fields.Many2one('ea.entity.organization.unit', string='Org Unit')
    application_mapping_ids = fields.Many2many('ea.entity.application', 'ea_rel_x017', 'rec_id', 'rel_id', string='Application Mapping')
    service_provider_id = fields.Many2one('ea.cybersecurity.vendor', string='Service Provider')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityCybersecurityStructureRequirements(models.Model):
    _name = 'ea.entity.cybersecurity.structure.requirements'
    _description = 'Cybersecurity Structure Requirement'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_req_sec', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_req_sec', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.cybersecurity.structure.requirements', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.cybersecurity.structure.requirements', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.cybersecurity.structure.requirements', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.cybersecurity.structure.requirements', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    project_ids = fields.Many2many('ea.entity.project', 'ea_rel_x018', 'rec_id', 'rel_id', string='Projects')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityGap(models.Model):
    _name = 'ea.entity.gap'
    _description = 'Gap'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_gap', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_gap', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.gap', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.gap', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.gap', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.gap', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    package_id = fields.Many2one('ea.entity.work.package', string='Work Package')
    affected_type_id = fields.Many2one('ea.entity.type', string='Affected Entity Type', ondelete='set null')
    affected_layer_id = fields.Many2one('ea.layer', string='Affected Layer', ondelete='set null')
    entity_line_ids = fields.One2many('ea.gap.entity', 'gap_id', string='Related Components')
    projects_ids = fields.Many2many('ea.entity.project', 'ea_rel_x019', 'rec_id', 'rel_id', string='Projects')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

    @api.onchange('package_id')
    def _onchange_package_id(self):
        pass

class EaEntityWorkPackage(models.Model):
    _name = 'ea.entity.work.package'
    _description = 'Work Package'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_wpackage', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_wpackage', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.work.package', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.work.package', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.work.package', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.work.package', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    affected_gap_ids = fields.One2many('ea.entity.gap', 'package_id', string='Affected Gaps')
    project_id = fields.Many2one('ea.entity.project', string='Project')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

class EaEntityProject(models.Model):
    _name = 'ea.entity.project'
    _description = 'Project'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_project', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_project', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.project', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.project', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.project', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.project', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    project_code = fields.Char(string='MoF Project Code')
    project_type = fields.Selection(SEL_PROJECT_TYPE, string='Project Type')
    project_other_types = fields.Char(string='Other Types')
    project_status = fields.Selection(SEL_PROJECT_STATUS, string='Project Status')
    project_stage = fields.Selection(SEL_PROJECT_STAGE, string='Project Stage')
    planned_start_date = fields.Date(string='Planned Start Date')
    start_date = fields.Date(string='Start Date')
    end_date = fields.Date(string='End Date')
    project_duration = fields.Integer(string='Duration', compute='_compute_project_duration')
    owner_id = fields.Many2one('ea.entity.organization.unit', string='Project Owner')
    project_manager_id = fields.Many2one('res.partner', string='Project Manager')
    currency_id = fields.Many2one('res.currency', string='Currency', required=True, ondelete='cascade', default=lambda self: self.env.company.currency_id)
    project_cost = fields.Monetary(string='Project Cost', currency_field='currency_id')
    project_estimated_cost = fields.Monetary(string='Project Estimated Cost', currency_field='currency_id')
    progress = fields.Integer(string='Progress')
    project_obstacles = fields.Html(string='Project Obstacles')
    project_notes = fields.Html(string='Project Notes')
    work_package_ids = fields.One2many('ea.entity.work.package', 'project_id', string='Work Packages')
    partner_ids = fields.Many2many('ea.entity.organization.unit', 'ea_rel_x020', 'rec_id', 'rel_id', string='Success Partners')
    objective_ids = fields.Many2many('ea.entity.ea.objective', 'ea_rel_010', 'b_id', 'a_id', string='Objectives')
    measure_ids = fields.Many2many('ea.entity.measure', 'ea_rel_015', 'b_id', 'a_id', string='Affected Measures')
    organization_ids = fields.Many2many('ea.entity.organization.unit', 'ea_rel_020', 'b_id', 'a_id', string='Organizational Units')
    initiative_ids = fields.Many2many('ea.entity.initiatives', 'ea_rel_061', 'a_id', 'b_id', string='Initiatives')
    ea_transition_ids = fields.Many2many('ea.transition', 'ea_rel_062', 'a_id', 'b_id', string='Transitions')
    related_project_ids = fields.Many2many('ea.entity.project', 'ea_rel_self_project', 'a_id', 'b_id', string='Related Projects')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)

    @api.depends('start_date', 'end_date')
    def _compute_project_duration(self):
        for rec in self:
            rec.project_duration = (rec.end_date - rec.start_date).days if rec.start_date and rec.end_date else 0

    @api.constrains('start_date', 'end_date')
    def _check_project_dates(self):
        for rec in self:
            if rec.start_date and rec.end_date and rec.end_date < rec.start_date:
                raise ValidationError(_('The end date must be after the start date.'))

class EaEntityInitiatives(models.Model):
    _name = 'ea.entity.initiatives'
    _description = 'Initiatives'
    _inherit = ['ea.entity.base']

    gap_ids = fields.Many2many('ea.entity.gap', 'eagr_initiative', 'rec_id', 'gap_id', string='Gaps')
    tags_ids = fields.Many2many('ea.entity.tags', 'eatg_initiative', 'rec_id', 'tag_id', string='Tags')
    version_parent_entity_id = fields.Many2one('ea.entity.initiatives', string='Parent', copy=False, index=True)
    version_previous_entity_id = fields.Many2one('ea.entity.initiatives', string='Previous', copy=False)
    version_next_entity_id = fields.Many2one('ea.entity.initiatives', string='Next', copy=False)
    version_entity_ids = fields.One2many('ea.entity.initiatives', 'version_parent_entity_id', string='Versions')
    versions_count = fields.Integer(string='Number of Versions', compute='_compute_versions_count')
    strategic_goal_ids = fields.Many2many('ea.entity.strategic.goal', 'ea_rel_006', 'b_id', 'a_id', string='Strategic Goals')
    pillar_ids = fields.Many2many('ea.entity.pillar', 'ea_rel_014', 'b_id', 'a_id', string='Pillars')
    indicator_ids = fields.Many2many('ea.entity.measure', 'ea_rel_019', 'b_id', 'a_id', string='Indicators')
    organization_ids = fields.Many2many('ea.entity.organization.unit', 'ea_rel_022', 'b_id', 'a_id', string='Organizational Units')
    project_ids = fields.Many2many('ea.entity.project', 'ea_rel_061', 'b_id', 'a_id', string='Projects')

    @api.depends('version_entity_ids')
    def _compute_versions_count(self):
        for rec in self:
            rec.versions_count = len(rec.version_entity_ids)


class ExtEaEntityChannel(models.Model):
    _inherit = 'ea.entity.channel'

    service_ids = fields.Many2many('ea.entity.business.service', 'ea_rel_032', 'b_id', 'a_id', string='Services')
    customer_ids = fields.Many2many('ea.entity.customer', 'ea_rel_047', 'b_id', 'a_id', string='Customers')
    step_ids = fields.Many2many('ea.entity.step', 'ea_rel_049', 'b_id', 'a_id', string='Step')


class ExtEaTransition(models.Model):
    _inherit = 'ea.transition'

    ea_entity_project_ids = fields.Many2many('ea.entity.project', 'ea_rel_062', 'b_id', 'a_id', string='Projects')
