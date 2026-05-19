from odoo import models, fields, api
from datetime import datetime, timedelta

class WizardCita(models.TransientModel):
    _name = 'wizard.cita'
    _description = 'Seleccionar fecha y servicio para cita'

    servicio_id = fields.Many2one('cita.servicio', string="Servicio", required=True)
    fecha = fields.Date(string="Día de la cita", required=True)
    citas_disponibles = fields.Char(string="Horas disponibles", readonly=True)

    def calcular_horas_disponibles(self):
        citas_model = self.env['cita.cita']
        servicio = self.servicio_id
        inicio = timedelta(hours=servicio.hora_inicio)
        fin = timedelta(hours=servicio.hora_fin)
        duracion = timedelta(minutes=servicio.duracion)

        horas = []
        current = datetime.combine(self.fecha, datetime.min.time()) + inicio
        end_time = datetime.combine(self.fecha, datetime.min.time()) + fin

        while current + duracion <= end_time:
            existentes = citas_model.search([('servicio_id', '=', servicio.id), ('fecha_hora', '=', current)])
            if len(existentes) < servicio.capacidad:
                horas.append(current.strftime('%H:%M'))
            current += duracion

        self.citas_disponibles = ', '.join(horas)