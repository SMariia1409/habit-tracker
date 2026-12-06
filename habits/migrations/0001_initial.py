import django.db.models.deletion
import django.utils.timezone
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="Category",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=100, unique=True, verbose_name="Название")),
                ("description", models.CharField(blank=True, max_length=255, verbose_name="Описание")),
            ],
            options={"verbose_name": "Категория", "verbose_name_plural": "Категории", "ordering": ["name"]},
        ),
        migrations.CreateModel(
            name="Habit",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=150, verbose_name="Название")),
                ("description", models.TextField(blank=True, verbose_name="Описание")),
                ("target_per_week", models.PositiveSmallIntegerField(default=7, verbose_name="Цель (раз в неделю)")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Создана")),
                ("category", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="habits", to="habits.category", verbose_name="Категория")),
                ("owner", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="habits", to=settings.AUTH_USER_MODEL, verbose_name="Владелец")),
            ],
            options={"verbose_name": "Привычка", "verbose_name_plural": "Привычки", "ordering": ["-created_at"]},
        ),
        migrations.CreateModel(
            name="Completion",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("date", models.DateField(default=django.utils.timezone.localdate, verbose_name="Дата")),
                ("comment", models.CharField(blank=True, max_length=255, verbose_name="Комментарий")),
                ("habit", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="completions", to="habits.habit", verbose_name="Привычка")),
            ],
            options={"verbose_name": "Отметка", "verbose_name_plural": "Отметки", "ordering": ["-date"]},
        ),
        migrations.AddConstraint(
            model_name="completion",
            constraint=models.UniqueConstraint(fields=("habit", "date"), name="unique_habit_date"),
        ),
    ]
