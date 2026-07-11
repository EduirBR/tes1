import uuid
from django.db import models

# Create your models here.

class PetsModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, unique=True, editable=False)
    name = models.CharField(max_length=24)
    species = models.CharField(max_length=32)
    age = models.PositiveIntegerField()
    breed = models.CharField(max_length=128)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'Pets'
        ordering = ['name']
