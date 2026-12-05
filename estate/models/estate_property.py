from odoo import models, fields, api 
from odoo.exceptions import UserError, ValidationError 
from odoo.tools import float_is_zero, float_compare 

class EstateProperty(models.Model):
    _name = "estate.property"
    _description = "Estate Property"

    name = fields.Char()
    description= fields.Text()
    date_availability=fields.Date()
    expected_price=fields.Float()
    selling_price=fields.Float()
    bedrooms= fields.Integer()
    living_area=fields.Integer()
    garden_area=fields.Integer() 
    state = fields.Selection( 
           selection=[('new', 'New'), ('offer_received', 'Offer Received'), 
                      ('offer_accepted', 'Offer Accepted'), ('sold', 'Sold'),
                     ('cancelled', 'Cancelled') ], default='new', copy=True,)


    _check_expected_price = models.Constraint(
       'CHECK(expected_price > 0)',
       'The expected price must be positive'
    )

    _check_selling_price = models.Constraint(
       'CHECK(selling_price >= 0)',
       'The selling price must be positive' 
    )

    
    total_area=fields.Integer(compute="_compute_total_area") 

    property_type_id= fields.Many2one('estate.property.type') 
    buyer_id = fields.Many2one('res.partner')
    sales_person_id = fields.Many2one('res.users', string="Salesman")

    offer_ids=fields.One2many("estate.property.offer","property_id") 
    best_price= fields.Float(compute="_compute_best_price", string="Best Offer") 
    tag_ids = fields.Many2many("estate.property.tag")
    
    @api.depends("offer_ids.price") 
    def _compute_best_price(self):
       for record in self:
          if record.offer_ids:
            record.best_price = max(record.offer_ids.mapped("price"))
          else:
             record.best_price = 0.0

    @api.depends("living_area", "garden_area") 
    def _compute_total_area(self):
        for record in self:
            record.total_area = record.living_area + record.garden_area 

    def sell_property(self): 
       for record in self:
          if record.state == 'cancelled':
              raise UserError("Cancelled properties cannot be sold")
       else:
          record.state = 'sold'

    def cancel_property(self):
       for record in self:
        if record.state == 'sold':
          raise UserError("Sold properties cannot be cancelled")
        else:
          record.state = 'cancelled'

    @api.constrains("expected_price", "selling_price")
    def check_valid_selling_price(self):
       for record in self:
          if float_compare(record.selling_price, 0.9 * record.expected_price, precision_digits=2) < 0 and not float_is_zero(record.selling_price, precision_digits=2):
             raise ValidationError("Selling price cannot be less than 90% of expected price")
