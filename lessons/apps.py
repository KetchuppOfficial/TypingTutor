"All application of the project"

from django.apps import AppConfig


class LessonsConfig(AppConfig):
    "Config for the lesson app"

    default_auto_field = "django.db.models.BigAutoField"
    name = "lessons"
    verbose_name = "Уроки и практика"
