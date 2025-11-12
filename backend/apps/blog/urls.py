from rest_framework.routers import DefaultRouter

from .views import BlogPostViewSet, CategoryViewSet, TagViewSet

router = DefaultRouter()
router.register('posts', BlogPostViewSet, basename='blog-posts')
router.register('categories', CategoryViewSet, basename='blog-categories')
router.register('tags', TagViewSet, basename='blog-tags')

urlpatterns = router.urls

