from django.db.models import Q
from rest_framework.request import Request
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from .serializers import DogsSerializer
from .models import DogsModels

class TestAPIView(APIView):
    def get(self, request: Request) -> Response:
        return Response({'message': 'Hello from TestAPIView!'})
    


class DogsModelViewSet(ModelViewSet):
    serializer_class = DogsSerializer
    queryset = DogsModels.objects.all()

    def get_queryset(self):
        queryset = self.queryset
        search = self.request.query_params.get('s')
        if search is not None:
            queryset = DogsModels.objects.filter(Q(name__icontains = search) | Q(color__icontains=search))
        return queryset

    @action(detail=True, methods=['GET'])
    def superdog(self, request, pk):
        dog: DogsModels = self.get_object()
        return Response(f'hola todos de parte de {dog.name}')
