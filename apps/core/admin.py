from django.contrib import admin
from .models import User, Job, Application


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "email", "role", "created_at")
    list_filter = ("role",)
    search_fields = ("name", "email")


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "posted_by", "created_at")
    search_fields = ("title",)
    list_filter = ("posted_by",)


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "job", "status", "applied_at")
    list_filter = ("status",)
    search_fields = ("user__name", "job__title")
