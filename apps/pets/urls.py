from rest_framework.routers import DefaultRouter
from .views import PetModelViewSet

router = DefaultRouter()
router.register(r'', PetModelViewSet)

urlpatterns = [
    
]+router.urls
