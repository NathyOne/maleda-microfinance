from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (
    AlertViewSet,
    AnalyticsOverviewView,
    HomepageContentViewSet,
    NewsletterSubscriptionCreateView,
    NewsletterSubscriptionListView,
    PublicHomepageContentView,
    PublicSiteConfigurationView,
    ResourceDocumentViewSet,
    SiteConfigurationView,
    StatisticViewSet,
    TeamMemberViewSet,
    TestimonialViewSet,
)

router = DefaultRouter()
router.register('homepage', HomepageContentViewSet, basename='homepage-content')
router.register('statistics', StatisticViewSet, basename='statistics')
router.register('team', TeamMemberViewSet, basename='team-members')
router.register('testimonials', TestimonialViewSet, basename='testimonials')
router.register('documents', ResourceDocumentViewSet, basename='documents')
router.register('alerts', AlertViewSet, basename='alerts')

urlpatterns = [
    path('site/', SiteConfigurationView.as_view(), name='site-configuration'),
    path('site/public/', PublicSiteConfigurationView.as_view(), name='public-site-configuration'),
    path('homepage/public/', PublicHomepageContentView.as_view(), name='public-homepage-content'),
    path('newsletter/', NewsletterSubscriptionCreateView.as_view(), name='newsletter-subscribe'),
    path('newsletter/subscribers/', NewsletterSubscriptionListView.as_view(), name='newsletter-subscribers'),
    path('analytics/overview/', AnalyticsOverviewView.as_view(), name='analytics-overview'),
]

urlpatterns += router.urls

