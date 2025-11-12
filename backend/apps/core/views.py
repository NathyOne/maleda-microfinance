from django.db.models import Count
from django.utils import timezone
from rest_framework import generics, viewsets
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.applications.models import JobApplication
from apps.blog.models import BlogPost
from apps.core.permissions import IsStaff, IsStaffOrReadOnly
from apps.core.serializers import (
    AlertSerializer,
    HomepageContentSerializer,
    NewsletterSubscriptionSerializer,
    ResourceDocumentSerializer,
    SiteConfigurationSerializer,
    StatisticSerializer,
    TeamMemberSerializer,
    TestimonialSerializer,
)
from apps.vacancies.models import Vacancy
from apps.contact.models import ContactMessage

from .models import (
    Alert,
    HomepageContent,
    NewsletterSubscription,
    ResourceDocument,
    SiteConfiguration,
    Statistic,
    TeamMember,
    Testimonial,
)


class SiteConfigurationView(generics.RetrieveUpdateAPIView):
    serializer_class = SiteConfigurationSerializer
    permission_classes = (IsStaff,)

    def get_object(self):
        obj, _created = SiteConfiguration.objects.get_or_create(pk=1)
        return obj


class PublicSiteConfigurationView(generics.RetrieveAPIView):
    serializer_class = SiteConfigurationSerializer
    permission_classes = (AllowAny,)

    def get_object(self):
        obj, _created = SiteConfiguration.objects.get_or_create(pk=1)
        return obj


class HomepageContentViewSet(viewsets.ModelViewSet):
    queryset = HomepageContent.objects.all()
    serializer_class = HomepageContentSerializer
    permission_classes = (IsStaff,)
    lookup_field = 'language'


class PublicHomepageContentView(generics.RetrieveAPIView):
    serializer_class = HomepageContentSerializer
    permission_classes = (AllowAny,)

    def get_object(self):
        language = self.request.query_params.get('language', 'en')
        return (
            HomepageContent.objects.filter(language=language, is_active=True)
            .order_by('-updated_at')
            .first()
            or HomepageContent.objects.filter(is_active=True).order_by('-updated_at').first()
        )


class StatisticViewSet(viewsets.ModelViewSet):
    queryset = Statistic.objects.all()
    serializer_class = StatisticSerializer
    permission_classes = (IsStaffOrReadOnly,)

    def get_queryset(self):
        queryset = super().get_queryset()
        language = self.request.query_params.get('language')
        if language:
            queryset = queryset.filter(language=language)
        if not self.request.user.is_authenticated or not self.request.user.is_staff:
            queryset = queryset.filter(is_active=True)
        return queryset.order_by('order')


class TeamMemberViewSet(viewsets.ModelViewSet):
    queryset = TeamMember.objects.all()
    serializer_class = TeamMemberSerializer
    permission_classes = (IsStaffOrReadOnly,)

    def get_queryset(self):
        queryset = super().get_queryset()
        language = self.request.query_params.get('language')
        if language:
            queryset = queryset.filter(language=language)
        if not self.request.user.is_authenticated or not self.request.user.is_staff:
            queryset = queryset.filter(is_active=True)
        return queryset.order_by('order', 'name')


class TestimonialViewSet(viewsets.ModelViewSet):
    queryset = Testimonial.objects.all()
    serializer_class = TestimonialSerializer
    permission_classes = (IsStaffOrReadOnly,)

    def get_queryset(self):
        queryset = super().get_queryset()
        language = self.request.query_params.get('language')
        if language:
            queryset = queryset.filter(language=language)
        if not self.request.user.is_authenticated or not self.request.user.is_staff:
            queryset = queryset.filter(is_active=True)
        featured = self.request.query_params.get('featured')
        if featured:
            queryset = queryset.filter(is_featured=True)
        return queryset


class ResourceDocumentViewSet(viewsets.ModelViewSet):
    queryset = ResourceDocument.objects.all()
    serializer_class = ResourceDocumentSerializer
    permission_classes = (IsStaffOrReadOnly,)

    def get_queryset(self):
        queryset = super().get_queryset()
        language = self.request.query_params.get('language')
        category = self.request.query_params.get('category')
        if language:
            queryset = queryset.filter(language=language)
        if category:
            queryset = queryset.filter(category=category)
        if not self.request.user.is_authenticated or not self.request.user.is_staff:
            queryset = queryset.filter(is_active=True)
        return queryset


class NewsletterSubscriptionCreateView(generics.CreateAPIView):
    queryset = NewsletterSubscription.objects.all()
    serializer_class = NewsletterSubscriptionSerializer
    permission_classes = (AllowAny,)


class NewsletterSubscriptionListView(generics.ListAPIView):
    queryset = NewsletterSubscription.objects.all()
    serializer_class = NewsletterSubscriptionSerializer
    permission_classes = (IsStaff,)


class AlertViewSet(viewsets.ModelViewSet):
    queryset = Alert.objects.all()
    serializer_class = AlertSerializer
    permission_classes = (IsStaffOrReadOnly,)

    def get_queryset(self):
        queryset = super().get_queryset()
        if not self.request.user.is_authenticated or not self.request.user.is_staff:
            now = timezone.now()
            queryset = queryset.filter(is_active=True, start_at__lte=now, end_at__gte=now)
        return queryset


class AnalyticsOverviewView(APIView):
    permission_classes = (IsStaff,)

    def get(self, request):
        now = timezone.now()
        past_30_days = now - timezone.timedelta(days=30)

        response = {
            'blog': {
                'total': BlogPost.objects.count(),
                'published': BlogPost.objects.filter(
                    published_status=BlogPost.PublishedStatus.PUBLISHED
                ).count(),
                'featured': BlogPost.objects.filter(is_featured=True).count(),
            },
            'vacancies': {
                'active': Vacancy.objects.filter(is_active=True).count(),
                'closed': Vacancy.objects.filter(is_active=False).count(),
            },
            'applications': {
                'total': JobApplication.objects.count(),
                'new_30d': JobApplication.objects.filter(applied_date__gte=past_30_days).count(),
            },
            'newsletter_subscribers': NewsletterSubscription.objects.count(),
            'recent_stats': {
                'new_subscribers_30d': NewsletterSubscription.objects.filter(
                    created_at__gte=past_30_days
                ).count(),
                'new_contacts_30d': ContactMessage.objects.filter(created_at__gte=past_30_days).count(),
            },
        }

        return Response(response)
