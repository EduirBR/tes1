import uuid
from django.db import models
from django.contrib.auth.models import AbstractBaseUser,BaseUserManager, PermissionsMixin

class UserManagerModel(BaseUserManager):
    def create_user(self, password, **extraField):
        user = self.model( **extraField)
        user.set_password(password)
        user.save()
        return user
    def set_password(self,password):
        self.model.set_password(self,raw_password=password)
        self.model.save()
        return self

    def create_superuser(self, **extraField):
        user = self.create_user(**extraField)
        print(f'Dando poder a: {user}')
        user.is_staff = True
        user.save()
        return user

class UserModel(AbstractBaseUser, PermissionsMixin):
    id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
    email = models.EmailField('email', unique=True)
    password = models.CharField(max_length=128, null=True, default=None)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    create_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    objects=UserManagerModel()
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['password',]

    class Meta:
        db_table = 'users'
