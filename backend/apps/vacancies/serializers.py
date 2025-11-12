from rest_framework import serializers

from .models import Vacancy


class VacancySerializer(serializers.ModelSerializer):
    class Meta:
        model = Vacancy
        fields = (
            'id',
            'title',
            'slug',
            'description',
            'requirements',
            'responsibilities',
            'deadline',
            'salary_range',
            'location',
            'job_type',
            'is_active',
            'created_at',
            'updated_at',
        )
        read_only_fields = ('slug', 'created_at', 'updated_at')

