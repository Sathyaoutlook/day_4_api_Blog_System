# ...existing code...
from rest_framework.routers import DefaultRouter
from .views import PostViewSet, CategoryViewSet
from django.urls import path, include

router = DefaultRouter()
router.register(r'posts', PostViewSet)
router.register(r'categories', CategoryViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
