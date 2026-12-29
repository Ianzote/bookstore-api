from rest_framework.routers import DefaultRouter

from order.views import OrderViewSet

from .views import CategoryViewSet, ProductViewSet

router = DefaultRouter()
router.register("product", ProductViewSet)
router.register("category", CategoryViewSet)
router.register("order", OrderViewSet)

urlpatterns = router.urls
