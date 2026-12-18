from odoo import _, fields, models


class IbeIdeaRejectWizard(models.TransientModel):
    _name = 'ibe.idea.reject.wizard'
    _description = "رفض فكرة"

    idea_id = fields.Many2one('ibe.idea', string="الفكرة", required=True)
    reason = fields.Text(string="سبب الرفض (يظهر لصاحب الفكرة)", required=True)

    def action_confirm(self):
        self.ensure_one()
        idea = self.idea_id
        idea._move_to('rejected')
        idea.portal_feedback = self.reason
        idea.message_post(
            body=_("نشكرك على مشاركتك. للأسف لم يتم قبول الفكرة في الوقت الحالي.\nالسبب: %s", self.reason),
            subtype_xmlid='mail.mt_comment',
            partner_ids=idea.partner_id.ids,
        )
        return {'type': 'ir.actions.act_window_close'}
