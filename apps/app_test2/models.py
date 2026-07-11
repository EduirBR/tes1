from django.db import models

class DogsModels(models.Model):
    name = models.CharField(max_length=100)
    color = models.CharField(max_length=50)
    age = models.IntegerField()

    def __str__(self):
        return self.name