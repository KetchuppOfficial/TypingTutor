"Forms"

from django import forms
from .models import Lesson


class LessonForm(forms.ModelForm):
    "Form for a lesson"

    class Meta:
        "Meta information for lessons form"

        model = Lesson
        fields = ["title", "text", "difficulty"]
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Например: Урок 1 - Домашний ряд",
                }
            ),
            "text": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 8,
                    "placeholder": "Введите текст для печати...",
                }
            ),
            "difficulty": forms.Select(attrs={"class": "form-control"}),
        }

    def clean_title(self):
        "Lesson's name validation"

        title = self.cleaned_data.get("title")
        if len(title) < 3:
            raise forms.ValidationError(
                "Название урока должно содержать минимум 3 символа"
            )
        if len(title) > 200:
            raise forms.ValidationError(
                "Название урока не должно превышать 200 символов"
            )
        return title

    def clean_text(self):
        "Lesson's text validation"

        text = self.cleaned_data.get("text")
        if len(text) < 20:
            raise forms.ValidationError(
                "Текст для печати должен содержать минимум 20 символов"
            )
        if len(text) > 5000:
            raise forms.ValidationError("Текст не должен превышать 5000 символов")
        return text


class PracticeForm(forms.Form):
    "Form for a practice"

    typed_text = forms.CharField(
        label="Введите текст",
        widget=forms.Textarea(
            attrs={
                "class": "form-control practice-textarea",
                "rows": 4,
                "placeholder": "Начните печатать здесь...",
            }
        ),
    )

    def __init__(self, original_text, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.original_text = original_text
        self.errors_count = 0

    def clean_typed_text(self):
        "Text validation and errors counting"
        typed = self.cleaned_data.get("typed_text", "")

        if not typed.strip():
            raise forms.ValidationError("Пожалуйста, введите текст для проверки")

        if len(typed) < 10:
            raise forms.ValidationError("Введите минимум 10 символов для проверки")

        errors = 0
        min_len = min(len(typed), len(self.original_text))
        for i in range(min_len):
            if typed[i] != self.original_text[i]:
                errors += 1

        errors += abs(len(typed) - len(self.original_text))

        self.errors_count = errors

        estimated_speed = max(30, min(400, 200 - errors + len(typed) / 10))
        self.estimated_speed = round(estimated_speed, 1)

        return typed
