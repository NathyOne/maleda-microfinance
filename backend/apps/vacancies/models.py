from django.db import models
from django.utils.text import slugify

from apps.core.models import TimeStampedModel


class Vacancy(TimeStampedModel):
    class JobType(models.TextChoices):
        FULL_TIME = 'full_time', 'Full-time'
        PART_TIME = 'part_time', 'Part-time'
        CONTRACT = 'contract', 'Contract'
        INTERN = 'intern', 'Internship'

    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True, blank=True)
    description = models.TextField()
    requirements = models.TextField()
    responsibilities = models.TextField(blank=True)
    deadline = models.DateField()
    salary_range = models.CharField(max_length=120, blank=True)
    location = models.CharField(max_length=120)
    job_type = models.CharField(max_length=20, choices=JobType.choices)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ('-created_at',)

    def __str__(self) -> str:
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
