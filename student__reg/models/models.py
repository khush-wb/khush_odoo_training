# -*- coding: utf-8 -*---

from odoo import models, fields, api


class student__reg(models.Model):
    _name = 'student__reg.student__reg'
    _description = 'student__reg.student__reg'

    name = fields.Char()
    value = fields.Integer()
    value2 = fields.Float(compute="_value_pc", store=True)
    description = fields.Text()

    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled')
    ], string="Status", default='draft')

    priority = fields.Selection([
        ('0', 'Low'),
        ('1', 'Normal'),
        ('2', 'High')
    ], string="Priority")

    partner_id = fields.Many2one('res.partner', required=True, string="Customer")
    line_ids = fields.One2many('sale.order.line', 'order_id', help="Order Lines",string="Order Lines")
    tag_ids = fields.Many2many('product.tag', string="Tags")


    @api.depends('value')
    def _value_pc(self):
        for record in self:
            record.value2 = float(record.value) / 100


class SaleOrder(models.Model):
    _inherit = 'sale.order'
    
    # Currency Rate
    currency_rate = fields.Float(
        string='Currency Rate',
        compute='_compute_currency_rate',
        store=True,
        digits=(12, 6),
        group_operator='avg',
        help='Exchange rate applied'
    )
    partner_id = fields.Many2one('res.partner', string="Customersssss")
    # Margin
    margin = fields.Float(
        string='Margin',
        
        store=True,
        group_operator='sum',
        help='Total margin amount'
    )
    
    # Tax Amount (use existing field)
    # amount_tax already exists in sale.order, don't redefine
    
    # Additional measures
    margin_percent = fields.Float(
        string='Customer ',
        store=True,
        group_operator='avg',
        help='Margin percentage'
    )
    
    order_count = fields.Integer(
        string='Order Count',
        default=1,
        group_operator='sum',
        help='Number of orders'
    )
    
    
    
# FIXED: SaleOrderLine compatibility-
class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'
    
    # Ensure margin field exists
    margin = fields.Float(
        string='CCMargin',
        store=True,
        help='Line margin amount'
    )
    
   



