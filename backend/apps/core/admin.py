from django.contrib import admin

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


@admin.register(SiteConfiguration)
class SiteConfigurationAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Brand', {'fields': ('site_name', 'tagline', 'mission_statement')}),
        ('Contact', {'fields': ('support_email', 'phone_primary', 'phone_secondary', 'address', 'map_embed_url')}),
        ('Social', {'fields': ('facebook_url', 'twitter_url', 'linkedin_url')}),
    )

    def has_add_permission(self, request):
        return not SiteConfiguration.objects.exists()


@admin.register(HomepageContent)
class HomepageContentAdmin(admin.ModelAdmin):
    list_display = ('language', 'hero_title', 'is_active', 'updated_at')
    list_filter = ('language', 'is_active')
    search_fields = ('hero_title', 'hero_subtitle')


@admin.register(Statistic)
class StatisticAdmin(admin.ModelAdmin):
    list_display = ('label', 'value', 'language', 'order', 'is_active')
    list_filter = ('language', 'is_active')
    search_fields = ('label', 'value')
    ordering = ('language', 'order')


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'language', 'order', 'is_active')
    list_filter = ('language', 'is_active')
    search_fields = ('name', 'role', 'email')
    ordering = ('language', 'order')


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('name', 'title', 'language', 'is_featured', 'is_active')
    list_filter = ('language', 'is_featured', 'is_active')
    search_fields = ('name', 'title', 'quote')


@admin.register(ResourceDocument)
class ResourceDocumentAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'language', 'is_active', 'updated_at')
    list_filter = ('category', 'language', 'is_active')
    search_fields = ('title', 'description')


@admin.register(NewsletterSubscription)
class NewsletterSubscriptionAdmin(admin.ModelAdmin):
    list_display = ('email', 'language', 'created_at')
    search_fields = ('email',)


@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ('message', 'severity', 'start_at', 'end_at', 'is_active')
    list_filter = ('severity', 'is_active')
    search_fields = ('message',)
