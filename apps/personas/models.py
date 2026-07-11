from django.db import models

class CarroModel(models.Model):
    marca = models.CharField(max_length=255)
    modelo = models.CharField(max_length=255)
    año = models.IntegerField()
    detalles = models.TextField(blank=True, default="",db_comment='Detalles adicionales del carro')

    class Meta:
        db_table = 'carro'


class PersonaModel(models.Model):
    nombre = models.CharField(max_length=255)
    apellido = models.CharField(max_length=255)
    edad = models.IntegerField()
    fk_carro = models.ForeignKey(CarroModel, on_delete=models.CASCADE)

    class Meta:
        db_table = 'persona'
