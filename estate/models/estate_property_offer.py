from odoo import models, fields

class EstatePropertyOffer(models.Model):
    _name = 'estate.property.offer'
    _description = 'Estate property offer'


    price = fields.Float(string='Offer Price')

    status =fields.Selection([('accepted', 'Accepted'), ('refused', 'Refused')], string='Status')
 
    partner_id = fields.Many2one('res.partner', string='Customer')

    property_id = fields.Many2one('estate.property', string='Property')