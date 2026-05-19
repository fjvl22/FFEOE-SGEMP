from odoo import models, fields

class Cita(models.Model):
    _name = 'cita.cita'
    _description = 'Cita reservada'

    servicio_id = fields.Many2one('cita.servicio', required=True)
    cliente = fields.Char(string="Nombre solicitante", required=True)
    fecha_hora = fields.Datetime(string="Fecha y hora", required=True)
    estado = fields.Selection([('pendiente', 'Pendiente'), ('confirmada', 'Confirmada'), ('cancelada', 'Cancelada')], default='pendiente')