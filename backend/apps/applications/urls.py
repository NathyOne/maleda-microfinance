from rest_framework.routers import DefaultRouter

from .views import JobApplicationViewSet

router = DefaultRouter()
router.register('', JobApplicationViewSet, basename='job-applications')

urlpatterns = router.urls

