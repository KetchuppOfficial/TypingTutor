"Uniform resource locators"

from django.urls import path
from . import views

app_name = "lessons"

urlpatterns = [
    path("", views.index, name="index"),
    path("lessons/", views.lesson_list, name="lesson_list"),
    path("practice/<int:pk>/", views.practice, name="practice"),
    path("add/", views.add_lesson, name="add_lesson"),
    path("edit/<int:pk>/", views.edit_lesson, name="edit_lesson"),
    path("delete/<int:pk>/", views.delete_lesson, name="delete_lesson"),
    path("results/", views.results, name="results"),
]
