"All project views"

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import models
from .models import Lesson, PracticeResult
from .forms import LessonForm, PracticeForm


def index(request):
    "Start page view"

    total_lessons = Lesson.objects.count()
    total_practices = PracticeResult.objects.count()
    avg_speed = PracticeResult.objects.aggregate(models.Avg("speed"))["speed__avg"] or 0
    total_errors = (
        PracticeResult.objects.aggregate(models.Sum("errors"))["errors__sum"] or 0
    )
    best_result = (
        PracticeResult.objects.select_related("lesson").order_by("-speed").first()
    )

    context = {
        "total_lessons": total_lessons,
        "total_practices": total_practices,
        "avg_speed": round(avg_speed, 1),
        "total_errors": total_errors,
        "best_result": best_result,
    }
    return render(request, "lessons/index.html", context)


def lesson_list(request):
    "Lessons list page view"
    lessons = Lesson.objects.all()
    return render(request, "lessons/lesson_list.html", {"lessons": lessons})


def practice(request, pk):
    "Practice page view"

    lesson = get_object_or_404(Lesson, pk=pk)

    if request.method != "POST":
        form = PracticeForm(lesson.text)
    else:
        form = PracticeForm(lesson.text, request.POST)
        if form.is_valid():
            typed_text = form.cleaned_data["typed_text"]
            errors = form.errors_count
            speed = form.estimated_speed

            PracticeResult.objects.create(
                lesson=lesson, typed_text=typed_text, errors=errors, speed=speed
            )

            messages.success(
                request,
                f"✅ Практика завершена! Ошибок: {errors}, Скорость: {speed} зн/мин",
            )
            return redirect("lessons:results")

    return render(
        request,
        "lessons/practice.html",
        {
            "lesson": lesson,
            "form": form,
        },
    )


def add_lesson(request):
    "Adding new lessons page view"

    if request.method != "POST":
        form = LessonForm()
    else:
        form = LessonForm(request.POST)
        if form.is_valid():
            lesson = form.save()
            messages.success(request, f'✅ Урок "{lesson.title}" успешно создан!')
            return redirect("lessons:lesson_list")

    return render(
        request,
        "lessons/lesson_form.html",
        {"form": form, "title": "Добавление урока"},
    )


def edit_lesson(request, pk):
    "Editing existing lessons page view"

    lesson = get_object_or_404(Lesson, pk=pk)

    if request.method != "POST":
        form = LessonForm(instance=lesson)
    else:
        form = LessonForm(request.POST, instance=lesson)
        if form.is_valid():
            lesson = form.save()
            messages.success(request, f'✅ Урок "{lesson.title}" успешно обновлён!')
            return redirect("lessons:lesson_list")

    return render(
        request,
        "lessons/lesson_form.html",
        {"form": form, "title": "✏️ Редактирование урока", "lesson": lesson},
    )


def delete_lesson(request, pk):
    "Deleting lessons page view"

    lesson = get_object_or_404(Lesson, pk=pk)

    if request.method == "POST":
        lesson_title = lesson.title
        lesson.delete()
        messages.success(request, f'🗑️ Урок "{lesson_title}" удалён')
        return redirect("lessons:lesson_list")

    return render(request, "lessons/lesson_confirm_delete.html", {"lesson": lesson})


def results(request):
    "Results page view"

    results = PracticeResult.objects.select_related("lesson").all()[:50]

    total_practices = PracticeResult.objects.count()
    avg_speed = PracticeResult.objects.aggregate(models.Avg("speed"))["speed__avg"] or 0
    total_errors = (
        PracticeResult.objects.aggregate(models.Sum("errors"))["errors__sum"] or 0
    )
    best_speed = (
        PracticeResult.objects.select_related("lesson").order_by("-speed").first()
    )

    context = {
        "results": results,
        "total_practices": total_practices,
        "avg_speed": round(avg_speed, 1),
        "total_errors": total_errors,
        "best_speed": best_speed,
    }
    return render(request, "lessons/results.html", context)
