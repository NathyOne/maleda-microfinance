from rest_framework import filters, viewsets
from rest_framework.permissions import AllowAny

from apps.core.permissions import IsStaffOrReadOnly

from .models import Vacancy
from .serializers import VacancySerializer


class VacancyViewSet(viewsets.ModelViewSet):
    serializer_class = VacancySerializer
    permission_classes = (IsStaffOrReadOnly,)
    filter_backends = (filters.SearchFilter, filters.OrderingFilter)
    search_fields = ('title', 'location', 'job_type')
    ordering_fields = ('deadline', 'created_at', 'title')
    lookup_field = 'slug'

    def get_queryset(self):
        queryset = Vacancy.objects.all().order_by('-created_at')
        user = self.request.user
        if not user.is_authenticated or not user.is_staff:
            queryset = queryset.filter(is_active=True)
        return queryset

    def get_permissions(self):
        if self.action in {'list', 'retrieve'}:
            return [AllowAny()]
        return super().get_permissions()
from django.shortcuts import render

# Create your views here.
