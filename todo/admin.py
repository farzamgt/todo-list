from django.contrib import admin

from .models import Task, Tag


@admin.register(Task)
class Admin(admin.ModelAdmin):
    list_display = ("content", "is_done", "created_at", "deadline")
    list_filter = ("is_done", "deadline", "tags")
    search_fields = ("content",)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
