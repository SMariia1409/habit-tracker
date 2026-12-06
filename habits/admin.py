from django.contrib import admin

from .models import Category, Completion, Habit


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "description")
    search_fields = ("name",)


@admin.register(Habit)
class HabitAdmin(admin.ModelAdmin):
    list_display = ("title", "owner", "category", "target_per_week", "created_at")
    list_filter = ("category", "created_at")
    search_fields = ("title", "description")


@admin.register(Completion)
class CompletionAdmin(admin.ModelAdmin):
    list_display = ("habit", "date", "comment")
    list_filter = ("date",)
