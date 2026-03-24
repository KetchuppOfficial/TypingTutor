"All project models"

from django.db import models
from django.urls import reverse


class Lesson(models.Model):
    "Model for a lesson"

    title = models.CharField("Название урока", max_length=200)
    text = models.TextField("Текст для печати")
    difficulty = models.CharField(
        "Сложность",
        max_length=10,
        choices=[
            ("easy", "Лёгкий"),
            ("medium", "Средний"),
            ("hard", "Сложный"),
        ],
    )
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)
    updated_at = models.DateTimeField("Дата обновления", auto_now=True)

    class Meta:
        "Meta information for lessons model"

        verbose_name = "Урок"
        verbose_name_plural = "Уроки"
        ordering = ["-created_at"]

    def get_absolute_url(self):
        "Tells Django how to calculate the canonical URL for an object of Lesson class"
        return reverse("lessons:practice", args=[str(self.id)])


class PracticeResult(models.Model):
    "Model for a typing practice result"

    lesson = models.ForeignKey(
        Lesson, on_delete=models.CASCADE, verbose_name="Урок", related_name="results"
    )
    typed_text = models.TextField("Введённый текст")
    errors = models.IntegerField("Количество ошибок")
    speed = models.FloatField("Скорость (знаков/мин)")
    created_at = models.DateTimeField("Дата практики", auto_now_add=True)

    class Meta:
        "Meta information for practice result model"

        verbose_name = "Результат практики"
        verbose_name_plural = "Результаты практики"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.lesson.title} - {self.speed} зн/мин, ошибок: {self.errors}"
