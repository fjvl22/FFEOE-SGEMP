from odoo import models, fields

class CitaServicio(models.Model):
    _name = 'cita.servicio'
    _description = 'Servicio de atención'

    name = fields.Char(string="Nombre del servicio", required=True)
    hora_inicio = fields.Float(string="Hora inicio")
    hora_fin = fields.Float(string="Hora fin")
    dias_semana = fields.Selection([('0', 'Lunes'), ('1', 'Martes'), ('2', 'Miércoles'), ('3', 'Jueves'), ('4', 'Viernes'), ('5', 'Sábado'), ('6', 'Domingo')], string="Días atención")
    duracion = fields.Integer(string="Duración cita (min)")
    capacidad = fields.Integer(string="Personas atendiendo")