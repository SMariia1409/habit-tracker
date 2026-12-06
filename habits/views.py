from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import CompletionForm, HabitForm, RegisterForm
from .models import Category, Completion, Habit


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.email = form.cleaned_data["email"]
            user.save()
            login(request, user)
            messages.success(request, "Регистрация прошла успешно!")
            return redirect("habits:list")
        messages.error(request, "Исправьте ошибки в форме.")
    else:
        form = RegisterForm()
    return render(request, "registration/register.html", {"form": form})


@login_required
def habit_list(request):
    habits = Habit.objects.filter(owner=request.user).select_related("category")
    q = request.GET.get("q", "").strip()
    cat = request.GET.get("category", "")
    if q:
        habits = habits.filter(Q(title__icontains=q) | Q(description__icontains=q))
    if cat.isdigit():
        habits = habits.filter(category_id=int(cat))
    habits = habits.annotate(total=Count("completions"))
    context = {
        "habits": habits,
        "categories": Category.objects.all(),
        "q": q,
        "selected_category": cat,
        "today": timezone.localdate(),
    }
    return render(request, "habits/habit_list.html", context)


@login_required
def habit_detail(request, pk):
    habit = get_object_or_404(Habit, pk=pk, owner=request.user)
    if request.method == "POST":
        form = CompletionForm(request.POST, habit=habit)
        if form.is_valid():
            completion = form.save(commit=False)
            completion.habit = habit
            completion.save()
            messages.success(request, "Отметка добавлена.")
            return redirect(habit)
        messages.error(request, "Не удалось добавить отметку.")
    else:
        form = CompletionForm(habit=habit)
    context = {
        "habit": habit,
        "completions": habit.completions.all()[:30],
        "form": form,
    }
    return render(request, "habits/habit_detail.html", context)


@login_required
def habit_create(request):
    if request.method == "POST":
        form = HabitForm(request.POST)
        if form.is_valid():
            habit = form.save(commit=False)
            habit.owner = request.user
            habit.save()
            messages.success(request, "Привычка создана.")
            return redirect(habit)
        messages.error(request, "Исправьте ошибки в форме.")
    else:
        form = HabitForm()
    return render(request, "habits/habit_form.html", {"form": form, "title": "Новая привычка"})


@login_required
def habit_update(request, pk):
    habit = get_object_or_404(Habit, pk=pk, owner=request.user)
    if request.method == "POST":
        form = HabitForm(request.POST, instance=habit)
        if form.is_valid():
            form.save()
            messages.success(request, "Изменения сохранены.")
            return redirect(habit)
        messages.error(request, "Исправьте ошибки в форме.")
    else:
        form = HabitForm(instance=habit)
    return render(request, "habits/habit_form.html", {"form": form, "title": "Редактирование привычки"})


@login_required
def habit_delete(request, pk):
    habit = get_object_or_404(Habit, pk=pk, owner=request.user)
    if request.method == "POST":
        habit.delete()
        messages.success(request, "Привычка удалена.")
        return redirect("habits:list")
    return render(request, "habits/habit_confirm_delete.html", {"habit": habit})


@login_required
def toggle_today(request, pk):
    habit = get_object_or_404(Habit, pk=pk, owner=request.user)
    if request.method == "POST":
        today = timezone.localdate()
        obj, created = Completion.objects.get_or_create(habit=habit, date=today)
        if created:
            messages.success(request, f"«{habit.title}» отмечена на сегодня.")
        else:
            obj.delete()
            messages.info(request, "Отметка за сегодня снята.")
    return redirect(request.POST.get("next") or "habits:list")


@login_required
def completion_delete(request, pk):
    completion = get_object_or_404(Completion, pk=pk, habit__owner=request.user)
    habit = completion.habit
    if request.method == "POST":
        completion.delete()
        messages.success(request, "Отметка удалена.")
    return redirect(habit)
