from django.core.exceptions import ValidationError
from rest_framework import serializers
from .models import UserModel
from .validators import PasswordStrengthValidator

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserModel
        exclude = ['password', 'is_staff', 'is_superuser', 'groups', 'user_permissions', 'last_login']

class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    repeat_password = serializers.CharField(write_only=True, required=True)
    role = serializers.SerializerMethodField()

    class Meta:
        model = UserModel
        fields = ['id', 'email', 'password', 'repeat_password', 'role']

    def get_role(self, obj: UserModel):
        return 'admin' if obj.is_staff else 'user'

    def validate_password(self, value):
        validator = PasswordStrengthValidator()
        try:
            validator.validate(value)
        except ValidationError as e:
            raise serializers.ValidationError(e.messages)
        return value

    def validate_email(self, value):
        if UserModel.objects.filter(email=value).exists():
            raise serializers.ValidationError('Este email ya está registrado.')
        return value

    def validate(self, data):
        if data['password'] != data['repeat_password']:
            raise serializers.ValidationError({'repeat_password': 'Las contraseñas no coinciden.'})
        return data

    def create(self, validated_data):
        validated_data.pop('repeat_password')
        password = validated_data.pop('password')
        user = UserModel(**validated_data)
        user.set_password(password)
        user.save()
        return user
