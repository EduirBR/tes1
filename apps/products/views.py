# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework import status
from .models import Product
from .serializers import ProductSerializer

class ProductListCreateView(APIView):
    """
    Vista para listar todos los productos o crear un nuevo producto.
    """

    def get(self, request):
        """
        Maneja solicitudes GET para listar todos los productos.
        """
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)

    def post(self, request:Request):
        """
        Maneja solicitudes POST para crear un nuevo producto.
        """
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ProductDetailView(APIView):
    """
    Vista para obtener, actualizar o eliminar un producto específico.
    """

    def get_object(self, pk):
        """
        Helper method para obtener un producto por su ID.
        """
        try:
            return Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            return None

    def get(self, request, pk):
        """
        Maneja solicitudes GET para obtener un producto específico.
        """
        product = self.get_object(pk)
        if product is None:
            return Response(
                {"error": "Producto no encontrado"}, status=status.HTTP_404_NOT_FOUND
            )
        serializer = ProductSerializer(product)
        return Response(serializer.data)

    def put(self, request, pk):
        """
        Maneja solicitudes PUT para actualizar un producto específico.
        """
        product = self.get_object(pk)
        if product is None:
            return Response(
                {"error": "Producto no encontrado"}, status=status.HTTP_404_NOT_FOUND
            )
        serializer = ProductSerializer(product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        """
        Maneja solicitudes DELETE para eliminar un producto específico.
        """
        product = self.get_object(pk)
        if product is None:
            return Response(
                {"error": "Producto no encontrado"}, status=status.HTTP_404_NOT_FOUND
            )
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class ProductsAPIView(APIView):

    def get_object(self, pk):
        """
        Helper method para obtener un producto por su ID.
        """
        try:
            return Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            return None


    def get(self, request: Request, pk=None):
        """
        Maneja solicitudes GET para listar todos los productos.
        """
        if pk:
            product = self.get_object(pk)
            if product is None:
                return Response(
                    {"error": "Producto no encontrado"}, status=status.HTTP_404_NOT_FOUND
                )
            serializer = ProductSerializer(product)
            return Response(serializer.data)
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)

    def post(self, request):
        """
        Maneja solicitudes POST para crear un nuevo producto.
        """
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
