from rest_framework import serializers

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


class SiteConfigurationSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteConfiguration
        fields = (
            'site_name',
            'tagline',
            'mission_statement',
            'support_email',
            'phone_primary',
            'phone_secondary',
            'address',
            'map_embed_url',
            'facebook_url',
            'twitter_url',
            'linkedin_url',
        )


class HomepageContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = HomepageContent
        fields = (
            'id',
            'hero_title',
            'hero_subtitle',
            'hero_cta_text',
            'hero_cta_link',
            'secondary_cta_text',
            'secondary_cta_link',
            'highlight_image',
            'language',
            'is_active',
            'created_at',
            'updated_at',
        )
        read_only_fields = ('created_at', 'updated_at')


class StatisticSerializer(serializers.ModelSerializer):
    class Meta:
        model = Statistic
        fields = (
            'id',
            'label',
            'value',
            'description',
            'order',
            'language',
            'is_active',
        )


class TeamMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeamMember
        fields = (
            'id',
            'name',
            'role',
            'bio',
            'email',
            'phone',
            'photo',
            'linkedin_url',
            'order',
            'language',
            'is_active',
        )


class TestimonialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Testimonial
        fields = (
            'id',
            'name',
            'title',
            'quote',
            'language',
            'is_featured',
            'is_active',
        )


class ResourceDocumentSerializer(serializers.ModelSerializer):
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = ResourceDocument
        fields = (
            'id',
            'title',
            'description',
            'category',
            'file',
            'file_url',
            'language',
            'is_active',
            'created_at',
            'updated_at',
        )
        read_only_fields = ('created_at', 'updated_at')

    def get_file_url(self, obj):
        request = self.context.get('request')
        if obj.file and request:
            return request.build_absolute_uri(obj.file.url)
        if obj.file:
            return obj.file.url
        return None


class NewsletterSubscriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsletterSubscription
        fields = ('id', 'email', 'language', 'consent', 'created_at')
        read_only_fields = ('created_at',)


class AlertSerializer(serializers.ModelSerializer):
    is_current = serializers.ReadOnlyField()

    class Meta:
        model = Alert
        fields = (
            'id',
            'message',
            'severity',
            'start_at',
            'end_at',
            'is_active',
            'is_current',
        )

