"Admin models"

from django.contrib import admin
from .models import Lesson, PracticeResult


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    "Admin model for a typing lesson"

    list_display = ("title", "difficulty", "created_at")
    list_filter = ("difficulty", "created_at")
    search_fields = ("title", "text")


@admin.register(PracticeResult)
class PracticeResultAdmin(admin.ModelAdmin):
    "Admin model for a typing practice result"

    list_display = ("lesson", "errors", "speed", "created_at")
    list_filter = ("created_at",)
