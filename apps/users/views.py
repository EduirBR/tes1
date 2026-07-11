from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

from apps.users.models import UserModel

from .serializers import UserRegisterSerializer, UserSerializer


class UserRegisterView(APIView):
    """View to handle user registration."""
    def post(self, request):
        serializer = UserRegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        refresh = RefreshToken.for_user(user)
        return Response(
            {
                'access': str(refresh.access_token),
                'refresh': str(refresh),
            },
            status=status.HTTP_201_CREATED,
        )

class UserProfileView(APIView):
    """View to retrieve the authenticated user's profile information."""
    permission_classes = [IsAuthenticated]
    def get(self, request):
        user: UserModel = request.user
        serializer = UserRegisterSerializer(user)
        return Response(serializer.data)


class AdminUsersView(APIView):
    """ View to list all users. Only accessible by admin users."""
    permission_classes = [IsAdminUser]
    def get(self, request):
        users = UserModel.objects.filter(is_staff=False)  # Exclude admin users from the list
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data)
