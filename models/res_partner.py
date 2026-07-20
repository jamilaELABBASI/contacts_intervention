from odoo import models, fields


class ResPartner(models.Model):
    _inherit = "res.partner"

    intervention_count  =   fields.Integer(string="Interventions",compute="_compute_intervention_count")

    def _compute_intervention_count(self):
        for partner in self:
            partner.intervention_count = self.env['intervention.management'].search_count([("client_id","=",partner.id)])

    def action_view_interventions(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": "Interventions",
            "res_model": "intervention.management",
            "view_mode": "list,form",
            "domain": [
                ("client_id","=",self.id),
            ]
        }






