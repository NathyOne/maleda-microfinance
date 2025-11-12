from rest_framework import filters, viewsets
from rest_framework.permissions import AllowAny

from apps.core.permissions import IsStaffOrReadOnly

from .models import BlogPost, Category, Tag
from .serializers import BlogPostSerializer, CategorySerializer, TagSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = (IsStaffOrReadOnly,)
    lookup_field = 'slug'


class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    permission_classes = (IsStaffOrReadOnly,)
    lookup_field = 'slug'


class BlogPostViewSet(viewsets.ModelViewSet):
    serializer_class = BlogPostSerializer
    permission_classes = (IsStaffOrReadOnly,)
    filter_backends = (filters.SearchFilter, filters.OrderingFilter)
    search_fields = ('title', 'content', 'tags__name', 'categories__name')
    ordering_fields = ('published_at', 'created_at', 'title')
    lookup_field = 'slug'

    def get_queryset(self):
        queryset = (
            BlogPost.objects.select_related('author')
            .prefetch_related('categories', 'tags')
            .order_by('-published_at', '-created_at')
        )
        user = self.request.user
        if not user.is_authenticated or not user.is_staff:
            queryset = queryset.filter(published_status=BlogPost.PublishedStatus.PUBLISHED)
        return queryset

    def get_permissions(self):
        if self.action in {'list', 'retrieve'}:
            return [AllowAny()]
        return super().get_permissions()

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
from django.shortcuts import render

# Create your views here.
