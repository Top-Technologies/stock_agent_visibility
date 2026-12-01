# -*- coding: utf-8 -*-
from odoo import fields, models


class ResUsers(models.Model):
    _inherit = "res.users"

    allowed_location_ids = fields.Many2many(
        comodel_name="stock.location",
        relation="res_users_stock_location_rel",
        column1="user_id",
        column2="location_id",
        string="Allowed Stock Locations",
        domain="[('usage', '=', 'internal')]",
        help="Internal stock locations visible to this user when assigned to the Stock Agent group.",
    )
