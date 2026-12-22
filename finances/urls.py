from django.urls import path, include
from rest_framework import routers
from . import views

router = routers.DefaultRouter()
router.register(r'categories', views.CategoryViewSet)
router.register(r'accounts', views.AccountViewSet)

urlpatterns = [
    path('', include(router.urls)),
]