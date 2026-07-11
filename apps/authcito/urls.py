from django.urls import path
from .views import BasicAuthApiView
urlpatterns = [
    path('', BasicAuthApiView.as_view())
]
