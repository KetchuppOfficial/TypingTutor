from django.core.management.base import BaseCommand
from django.core.management import call_command


class Command(BaseCommand):
    help = "Загружает начальные уроки из фикстуры"

    def handle(self, *args, **options):
        try:
            call_command("loaddata", "initial_lessons.json")
            self.stdout.write(
                self.style.SUCCESS("✅ Начальные уроки успешно загружены")
            )
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"❌ Ошибка загрузки: {e}"))
