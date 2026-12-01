# -*- coding: utf-8 -*-
{
    "name": "Agent-Based Stock Visibility",
    "version": "18.0.1.0.0",
    "category": "Inventory/Inventory",
    "summary": "Restricted stock visibility for agent users by assigned locations",
    "description": """
Agent-Based Stock Visibility
============================
Provides a dedicated read-only Stock Agent security group, location-level
record rules on stock quants and locations, and a limited available-stock
list view without valuation, costs, or inventory editing actions.
    """,
    "author": "Custom",
    "license": "LGPL-3",
    "depends": ["stock"],
    "data": [
        "security/security.xml",
        "security/ir.model.access.csv",
        "views/res_users_views.xml",
        "views/stock_agent_views.xml",
    ],
    "installable": True,
    "application": False,
}
