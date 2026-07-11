from rest_framework import serializers
from rest_framework.exceptions import ValidationError
from .models import PetsModel

class PetSerializer(serializers.ModelSerializer):

    class Meta:
        model = PetsModel
        fields = '__all__'
    
    def validate_age(self, age):
        if age > 100:
            raise ValidationError('La edad no puede exceder 100')
        return age
