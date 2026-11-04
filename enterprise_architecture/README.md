# Enterprise Architecture / البنية المؤسسية (Odoo 18)

Standalone module - depends only on `base` and `mail`.

## Install
1. Copy the `enterprise_architecture` folder into your Odoo 18 addons path.
2. Restart Odoo, enable developer mode, Apps > Update Apps List.
3. Install **Enterprise Architecture**. For the Arabic UI, activate the Arabic language
   (the module ships `i18n/ar.po`).
4. Give users the group *Enterprise Architecture / User* (or *Manager* for settings).

## Content
* Dashboard, Reference Model, Strategic Alignment, Business, Beneficiary Experience,
  Application, Data, Technology, Cybersecurity, Roadmap, Reports, Settings.
* 51 element models (one per architecture element), each with the same lifecycle:
  Draft > In-Review > Posted (editing a posted element sends it back to review),
  change type (Idea / Planned / Build / Active / Maintain / Optimize / Sunset / Retired),
  gaps, transitions (phases), tags, versions, chatter, auto reference numbers.
* Seed data: 8 layers, 51 components with their element types and sequences,
  component types and component relations.
* 24 reports (pivot / graph / list), a layered model diagram, a per-element flow view.
