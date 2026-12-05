from odoo import api, models, fields 
from odoo.exceptions import UserError 

class EstatePropertyOffer(models.Model):  
    _name="estate.property.offer"
    _description = "Estate Property Offer"

    price = fields.Float()
    partner_id =fields.Many2one('res.partner', required=True)
    property_id =fields.Many2one('estate.property', required=True) 
    
    status = fields.Selection(selection=[('accepted', 'Accepted'), ('refused', 'Refused')]) #session4

    _check_offer_price=models.Constraint(
        'CHECK(price>0)',
        'The offer price must be  more than 0'
    )

    def accept_offer(self): 
        for record in self:
            if record.property_id.state == "offer_accepted":
               raise UserError("This property already has an accepted offer")       
            record.status = 'accepted'
            record.property_id.write({
                "buyer_id" : record.partner_id.id,
                "selling_price":record.price,
                "state":"offer_accepted" ,
            })   

    def refuse_offer(self):
        for record in self:
            if record.status == 'accepted':
                raise UserError("Accepted Properties  cant be refused")
            else:
                record.status = 'refused'