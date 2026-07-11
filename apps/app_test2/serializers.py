from rest_framework import serializers
from rest_framework.exceptions import ValidationError
from .models import DogsModels

class DogsReadSerializers(serializers.ModelSerializer):
    breed = serializers.CharField(read_only=True, source='color')
    class Meta:
        model = DogsModels
        exclude = ('color',)
        

class DogsSerializer(serializers.ModelSerializer):
    class Meta:
        model = DogsModels
        fields = '__all__'
    
    def validate_age(self, data):
        try:
            int(data)
        except:
            raise ValidationError('edad debe ser un numero entero')
        if data < 0 or data > 100:
            raise ValidationError('suministre una edad valida')
        return data

    def to_internal_value(self, data):
        return super().to_internal_value(data)
    
    def validate(self, attrs):
        return super().validate(attrs)
    
    def update(self, instance, validated_data):
        return super().update(instance, validated_data)
    
    def create(self, validated_data):
        return super().create(validated_data)
    
    def to_representation(self, instance):
        return DogsReadSerializers(instance).data
