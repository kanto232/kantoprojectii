from .views import CategoryViewSet, ProductViewSet, ProductImageViewSet
from django.urls import path, include
from rest_framework import routers
router = routers.SimpleRouter()
router.register(r'categories', CategoryViewSet, basename='categories')
router.register(r'products', ProductViewSet, basename='products')
router.register(r'product_Images', ProductImageViewSet, basename='product_Images')



urlpatterns = [
    path('', include(router.urls)),

]