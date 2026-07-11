from django.contrib import admin
from django.urls import path, include
from apps.app_test.views import hola_mundo, HelloAPIView
from .view import HelloWorldView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)



urlpatterns = [
    path('/', HelloWorldView.as_view(), name='hello_world'),
    path('api/login', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
    path('api/auth', include('apps.authcito.urls')),
    path('hola/', hola_mundo, ),
    path('hello-api/', HelloAPIView.as_view(), ),
    path('app-test2/', include('apps.app_test2.urls')),
    path('products/', include('apps.products.urls')),
    path('pets/', include('apps.pets.urls')),
    path('api/users', include('apps.users.urls')),
]
