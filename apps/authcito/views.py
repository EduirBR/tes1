from django.contrib.auth.models import AnonymousUser
from rest_framework.views import APIView
from rest_framework.request import Request
from rest_framework.response import Response

class BasicAuthApiView(APIView):

    def get(self, request:Request):

        print(type(request.user))
        data = {
            'data':request.headers,
        }
        return Response(data)
