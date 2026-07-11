from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import TestAPIView, DogsModelViewSet

router = DefaultRouter()
router.register(r'dogs', DogsModelViewSet, basename='dogs')

urlpatterns = [
    path('hello/', TestAPIView.as_view(), name='test-api'),
]+router.urls
