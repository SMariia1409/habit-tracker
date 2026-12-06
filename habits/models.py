from datetime import timedelta

from django.conf import settings
from django.db import models
from django.urls import reverse
from django.utils import timezone


class Category(models.Model):
    name = models.CharField("Название", max_length=100, unique=True)
    description = models.CharField("Описание", max_length=255, blank=True)

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Habit(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
        related_name="habits", verbose_name="Владелец",
    )
    category = models.ForeignKey(
        Category, on_delete=models.PROTECT,
        related_name="habits", verbose_name="Категория",
    )
    title = models.CharField("Название", max_length=150)
    description = models.TextField("Описание", blank=True)
    target_per_week = models.PositiveSmallIntegerField("Цель (раз в неделю)", default=7)
    created_at = models.DateTimeField("Создана", auto_now_add=True)

    class Meta:
        verbose_name = "Привычка"
        verbose_name_plural = "Привычки"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("habits:detail", args=[self.pk])

    def done_today(self):
        return self.completions.filter(date=timezone.localdate()).exists()

    def streak(self):
        """Количество дней подряд (до сегодня или вчера)."""
        dates = set(self.completions.values_list("date", flat=True))
        day = timezone.localdate()
        if day not in dates:
            day -= timedelta(days=1)
        count = 0
        while day in dates:
            count += 1
            day -= timedelta(days=1)
        return count


class Completion(models.Model):
    habit = models.ForeignKey(
        Habit, on_delete=models.CASCADE,
        related_name="completions", verbose_name="Привычка",
    )
    date = models.DateField("Дата", default=timezone.localdate)
    comment = models.CharField("Комментарий", max_length=255, blank=True)

    class Meta:
        verbose_name = "Отметка"
        verbose_name_plural = "Отметки"
        ordering = ["-date"]
        constraints = [
            models.UniqueConstraint(fields=["habit", "date"], name="unique_habit_date"),
        ]

    def __str__(self):
        return f"{self.habit.title} - {self.date}"
