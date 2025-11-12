from django.contrib import admin

from .models import JobApplication


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ('applicant_name', 'vacancy', 'status', 'applied_date')
    list_filter = ('status', 'vacancy')
    search_fields = ('applicant_name', 'email', 'vacancy__title')
    readonly_fields = ('applied_date',)
