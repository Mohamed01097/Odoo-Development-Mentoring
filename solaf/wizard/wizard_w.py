from odoo import api, fields, models, _


class WizardWizard(models.TransientModel):
    _name = 'solaf.wizard.wizard'
    _description = 'Wizard Wizard'

    advance_id = fields.Many2one('solaf.solaf' , readonly=True)
    reason_of_rejection = fields.Char(string='Reason Of Rejection' ,required=True)



    def action_confirm_reject(self):
        self.ensure_one()
        advance =self.advance_id
        advance.write({'rejection_reason': self.reason_of_rejection.strip()})
        advance.state = 'rejected'
        # advance._set_state('rejected')
        # advance._close_review_activities()
        advance.message_post(body=_('Advance rejected. Reason: %s') % self.reason_of_rejection.strip())
        return {'type': 'ir.actions.act_window_close'}


