from ipdb import set_trace as st
from rest_framework.viewsets import ModelViewSet
from rest_framework.pagination import PageNumberPagination, LimitOffsetPagination
from utils.views import CustomPaginationClass
from .models import PetsModel
from .serializers import PetSerializer

class PetModelViewSet(ModelViewSet):
    queryset = PetsModel.objects.all()
    serializer_class = PetSerializer
    # pagination_class = CustomPaginationClass

    def create(self, request, *args, **kwargs):
        st()
        print("esto es otra linea")
        return super().create(request, *args, **kwargs)
