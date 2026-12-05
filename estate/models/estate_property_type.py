from odoo import models, fields

class EstatePropertyType(models.Model):
    _name="estate.property.type"
    _description="Estate Property Type"

    name = fields.Char() 

    _unique_type_name = models.Constraint(
        'UNIQUE(name)',
        'A property type must be unique'
    )
