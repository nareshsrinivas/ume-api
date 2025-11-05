from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SampleModelViewSet

router = DefaultRouter()
router.register(r'samples', SampleModelViewSet, basename='sample')

urlpatterns = [
    path('', include(router.urls)),
]

