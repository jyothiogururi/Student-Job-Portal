from django.contrib import admin
from .models import Job, JobApplication


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'company',
        'location',
        'salary'
    )

    search_fields = (
        'title',
        'company',
        'location'
    )


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):

    list_display = (
        'student',
        'job',
        'applied_date',
        'status'
    )

    list_filter = (
        'status',
        'applied_date'
    )

    search_fields = (
        'student__username',
        'job__title'
    )