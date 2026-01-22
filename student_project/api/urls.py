# from django.urls import path
# from .views import ProductListCreateAPI,ProductDetailAPI

# urlpatterns = [
#     path('products/', ProductListCreateAPI.as_view(), name='product-list'),
#     path('products/<int:pk>/', ProductDetailAPI.as_view(), name='product-detail'),]
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductsViewSet,LoginAPI

router = DefaultRouter()
router.register('products', ProductsViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('login/', LoginAPI.as_view(), name='api-login'),
]