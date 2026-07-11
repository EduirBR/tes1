from django.urls import path
from .views import ProductListCreateView, ProductDetailView

urlpatterns = [
    # URL para listar y crear productos
    path('', ProductListCreateView.as_view(), name='product-list-create'),
    # URL para obtener, actualizar o eliminar un producto específico
    path('<pk>/', ProductDetailView.as_view(), name='product-detail'),
]
