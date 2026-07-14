from django.contrib import admin
from .models import Employer, Candidate, Job, Application


@admin.register(Employer)
class EmployerAdmin(admin.ModelAdmin):
    list_display = ("id", "company_name", "user", "industry", "created_at")
    search_fields = ("company_name", "user__username")


@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "user", "experience_years", "created_at")
    search_fields = ("full_name", "user__username")


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "employer", "location", "is_active", "created_at")
    list_filter = ("is_active", "employer")
    search_fields = ("title",)


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("id", "candidate", "job", "status", "applied_at")
    list_filter = ("status",)
    search_fields = ("candidate__full_name", "job__title")
