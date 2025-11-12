from rest_framework import viewsets
from rest_framework.permissions import AllowAny

from apps.core.permissions import IsStaff

from .models import ContactMessage
from .serializers import ContactMessageSerializer


class ContactMessageViewSet(viewsets.ModelViewSet):
    queryset = ContactMessage.objects.all().order_by('-created_at')
    serializer_class = ContactMessageSerializer

    def get_permissions(self):
        if self.action == 'create':
            return [AllowAny()]
        return [IsStaff()]
from django.shortcuts import render

# Create your views here.
