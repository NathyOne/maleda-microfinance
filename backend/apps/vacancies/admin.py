from django.contrib import admin

from .models import Vacancy


@admin.register(Vacancy)
class VacancyAdmin(admin.ModelAdmin):
    list_display = ('title', 'job_type', 'location', 'deadline', 'is_active')
    list_filter = ('job_type', 'is_active', 'location')
    search_fields = ('title', 'description', 'requirements')
    prepopulated_fields = {'slug': ('title',)}
    ordering = ('-created_at',)
