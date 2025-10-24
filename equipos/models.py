from django.db import models

class Equipo(models.Model):
    nombre = models.CharField(max_length=100)
    categoria_option = [
        ('proyector', 'Proyector'),
        ('notebook', 'Notebook'),
        ('impresora', 'Impresora'),
    ]
    categoria = models.CharField(max_length=20, choices=categoria_option)
    estado_option = [
        ('operativo', 'Operativo'),
        ('en_reparacion', 'En Reparación'),
        ('dado de baja', 'Dado de Baja'),
    ]
    estado = models.CharField(max_length=20, choices=estado_option)
    fecha_ingreso = models.DateField()
    ubicacion = models.CharField(max_length=100)