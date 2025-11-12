from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class SiteConfiguration(TimeStampedModel):
    site_name = models.CharField(max_length=120, default='Maleda Microfinance')
    tagline = models.CharField(max_length=200, blank=True)
    mission_statement = models.TextField(blank=True)
    support_email = models.EmailField(blank=True)
    phone_primary = models.CharField(max_length=30, blank=True)
    phone_secondary = models.CharField(max_length=30, blank=True)
    address = models.CharField(max_length=255, blank=True)
    map_embed_url = models.URLField(blank=True)
    facebook_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)

    class Meta:
        verbose_name = 'Site Configuration'

    def save(self, *args, **kwargs):
        self.pk = 1  # enforce singleton pattern
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.site_name


class HomepageContent(TimeStampedModel):
    hero_title = models.CharField(max_length=200)
    hero_subtitle = models.TextField(blank=True)
    hero_cta_text = models.CharField(max_length=80, blank=True)
    hero_cta_link = models.URLField(blank=True)
    secondary_cta_text = models.CharField(max_length=80, blank=True)
    secondary_cta_link = models.URLField(blank=True)
    highlight_image = models.ImageField(upload_to='homepage/', blank=True, null=True)
    language = models.CharField(max_length=10, default='en')
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ('language', 'is_active')
        verbose_name = 'Homepage Content'

    def clean(self):
        if self.is_active:
            existing = HomepageContent.objects.filter(language=self.language, is_active=True)
            if self.pk:
                existing = existing.exclude(pk=self.pk)
            if existing.exists():
                raise ValidationError('Only one active homepage content entry per language is allowed.')

    def __str__(self) -> str:
        return f"{self.language.upper()} Homepage Content"


class Statistic(TimeStampedModel):
    label = models.CharField(max_length=120)
    value = models.CharField(max_length=60)
    description = models.CharField(max_length=255, blank=True)
    order = models.PositiveIntegerField(default=0)
    language = models.CharField(max_length=10, default='en')
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ('order',)

    def __str__(self) -> str:
        return f"{self.label} ({self.language})"


class TeamMember(TimeStampedModel):
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    bio = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    photo = models.ImageField(upload_to='team/', blank=True, null=True)
    linkedin_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)
    language = models.CharField(max_length=10, default='en')
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ('order', 'name')

    def __str__(self) -> str:
        return self.name


class Testimonial(TimeStampedModel):
    name = models.CharField(max_length=120)
    title = models.CharField(max_length=120, blank=True)
    quote = models.TextField()
    language = models.CharField(max_length=10, default='en')
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ('-is_featured', '-created_at')

    def __str__(self) -> str:
        return f"{self.name} - {self.title}"


class ResourceDocument(TimeStampedModel):
    class Category(models.TextChoices):
        APPLICATION = 'application', 'Application Form'
        POLICY = 'policy', 'Policy'
        REPORT = 'report', 'Report'
        OTHER = 'other', 'Other'

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=20, choices=Category.choices, default=Category.OTHER)
    file = models.FileField(upload_to='documents/')
    is_active = models.BooleanField(default=True)
    language = models.CharField(max_length=10, default='en')

    class Meta:
        ordering = ('title',)

    def __str__(self) -> str:
        return self.title


class NewsletterSubscription(TimeStampedModel):
    email = models.EmailField(unique=True)
    language = models.CharField(max_length=10, default='en')
    consent = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Newsletter Subscription'
        verbose_name_plural = 'Newsletter Subscriptions'

    def __str__(self) -> str:
        return self.email


class Alert(TimeStampedModel):
    message = models.CharField(max_length=255)
    severity = models.CharField(
        max_length=20,
        choices=[('info', 'Info'), ('success', 'Success'), ('warning', 'Warning'), ('error', 'Error')],
        default='info',
    )
    start_at = models.DateTimeField()
    end_at = models.DateTimeField()
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='alerts',
    )
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ('-start_at',)

    def __str__(self) -> str:
        return f"{self.get_severity_display()} alert"

    @property
    def is_current(self) -> bool:
        from django.utils import timezone

        now = timezone.now()
        return self.is_active and self.start_at <= now <= self.end_at
