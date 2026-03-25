from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import FlagViewSet, KeywordViewSet, ScanView

router = DefaultRouter()
router.register('keywords', KeywordViewSet, basename='keyword')
router.register('flags', FlagViewSet, basename='flag')

urlpatterns = [
    path('', include(router.urls)),
    path('scan/', ScanView.as_view(), name='scan'),
]
