from odoo import models, fields


class ResPartner(models.Model):
    _inherit = "res.partner"


    intervention_ids = fields.One2many(
        "intervention.management",
        "client_id",
        string="Interventions"
    )


    intervention_count = fields.Integer(
        compute="_compute_intervention_count"
    )


    intervention_open_count = fields.Integer(
        compute="_compute_intervention_count"
    )


    intervention_done_count = fields.Integer(
        compute="_compute_intervention_count"
    )


    intervention_urgent_count = fields.Integer(
        compute="_compute_intervention_count"
    )


    def _compute_intervention_count(self):

        for partner in self:

            interventions = self.env[
                "intervention.management"
            ].search([
                ("client_id", "=", partner.id)
            ])


            partner.intervention_count = len(interventions)


            partner.intervention_open_count = len(
                interventions.filtered(
                    lambda x: x.state in [
                        "nouveau",
                        "en_cours"
                    ]
                )
            )


            partner.intervention_done_count = len(
                interventions.filtered(
                    lambda x: x.state == "termine"
                )
            )


            partner.intervention_urgent_count = len(
                interventions.filtered(
                    lambda x: x.priorite == "Haute"
                )
            )



    def action_view_interventions(self):

        return {
            "type": "ir.actions.act_window",
            "name": "Interventions",
            "res_model": "intervention.management",
            "view_mode": "list,form",
            "domain": [
                ("client_id", "=", self.id)
            ],
        }



    def action_view_open_interventions(self):

        return {
            "type": "ir.actions.act_window",
            "name": "Interventions en cours",
            "res_model": "intervention.management",
            "view_mode": "list,form",
            "domain": [
                ("client_id", "=", self.id),
                ("state", "in", [
                    "nouveau",
                    "en_cours"
                ])
            ],
        }



    def action_view_done_interventions(self):

        return {
            "type": "ir.actions.act_window",
            "name": "Interventions terminées",
            "res_model": "intervention.management",
            "view_mode": "list,form",
            "domain": [
                ("client_id", "=", self.id),
                ("state", "=", "termine")
            ],
        }



    def action_view_urgent_interventions(self):

        return {
            "type": "ir.actions.act_window",
            "name": "Interventions urgentes",
            "res_model": "intervention.management",
            "view_mode": "list,form",
            "domain": [
                ("client_id", "=", self.id),
                ("priorite", "=", "Haute")
            ],
        }