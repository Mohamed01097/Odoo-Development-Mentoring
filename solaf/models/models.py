from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class solaf(models.Model):
    _name = 'solaf.solaf'
    _description = 'solaf.solaf'
    _inherit = ['mail.activity.mixin', 'mail.thread']

    name = fields.Char()
    amount = fields.Float(store=True)
    employee_id = fields.Many2one('hr.employee', default=lambda self: self.env.user.employee_id.id)
    manager_id = fields.Many2one('res.users')
    reason = fields.Text()
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('submitted', 'Submitted'),
            ('approved', 'Approved'),
            ('rejected', 'Rejected'),

        ]
        , default='draft'
    )
    rejection_reason = fields.Text()
    done_datetime = fields.Datetime()

    @api.onchange('employee_id')
    def _onchange_employee_id(self):
        for employee in self:
            if employee.employee_id:
                employee.manager_id = employee.employee_id.parent_id.user_id or False

    def action_submit(self):
        for rec in self:
            rec.state = 'submitted'
            rec.activity_schedule(
                'mail.mail_activity_data_todo',
                user_id=rec.manager_id.id,
                summary=f'Employee {rec.employee_id.name} has new request of {rec.reason}',
                note='New Request',
            )

    def action_approved(self):
        finance = self.env.ref('solaf.group_advance_finance')
        for rec in self:
            rec.state = 'approved'
            for user in finance.user_ids:
                rec.activity_schedule(
                    'mail.mail_activity_data_todo',
                    user_id=user.id,
                    summary=f'Approved Request: {rec.name} ({rec.employee_id.name})',
                    note=f'Request of amount {rec.amount} has been approved by manager and needs finance processing.',
                )

    def action_rejected(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window', 'name': _('Reject Advance'),
            'res_model': 'solaf.wizard.wizard', 'view_mode': 'form',
            'target': 'new', 'context': {'default_advance_id': self.id},
        }
class MailActivity(models.Model):
    _inherit = 'mail.activity'

    def _action_done(self, feedback=False, attachment_ids=None):
        solaf_records_to_update = {}
        now_dt = fields.Datetime.now()

        for activity in self:
            if activity.res_model == 'solaf.solaf' and activity.res_id:
                solaf_records_to_update[activity.res_id] = now_dt

        res = super()._action_done(feedback=feedback, attachment_ids=attachment_ids)

        for solaf_id, dt in solaf_records_to_update.items():
            rec = self.env['solaf.solaf'].browse(solaf_id).exists()
            if rec:
                rec.write({'done_datetime': dt})

        return res