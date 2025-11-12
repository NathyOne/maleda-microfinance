from rest_framework import serializers

from .models import JobApplication


class JobApplicationSerializer(serializers.ModelSerializer):
    vacancy_title = serializers.CharField(source='vacancy.title', read_only=True)

    class Meta:
        model = JobApplication
        fields = (
            'id',
            'vacancy',
            'vacancy_title',
            'applicant_name',
            'email',
            'phone',
            'resume',
            'cover_letter',
            'applied_date',
            'status',
            'notes',
        )
        read_only_fields = ('applied_date', 'status', 'notes')

