from rest_framework import viewsets
from rest_framework.permissions import AllowAny

from apps.core.permissions import IsStaff

from .models import JobApplication
from .serializers import JobApplicationSerializer


class JobApplicationViewSet(viewsets.ModelViewSet):
    queryset = JobApplication.objects.select_related('vacancy').order_by('-applied_date')
    serializer_class = JobApplicationSerializer

    def get_permissions(self):
        if self.action == 'create':
            return [AllowAny()]
        return [IsStaff()]
from django.shortcuts import render

# Create your views here.
