from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework.response import Response

@api_view(['GET'])
def hola_mundo(request):
    return Response({'mensaje': 'Hola, mundo!'})


class HelloAPIView(APIView):
    def get(self, request):
        return Response({'mensaje': 'Hola desde APIView!'})
