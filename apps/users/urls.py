from django.urls import path
from .views import UserRegisterView, UserProfileView, AdminUsersView

urlpatterns = [
    path('', AdminUsersView.as_view(), name='admin-users-list'),
    path('/register', UserRegisterView.as_view(), name='user-register'),
    path('/me', UserProfileView.as_view(), name='user-profile'),
]
