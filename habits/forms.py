from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.utils import timezone

from .models import Habit, Completion


class HabitForm(forms.ModelForm):
    class Meta:
        model = Habit
        fields = ["title", "category", "description", "target_per_week"]
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}

    def clean_title(self):
        title = self.cleaned_data["title"].strip()
        if len(title) < 3:
            raise forms.ValidationError("Название должно содержать минимум 3 символа.")
        return title

    def clean_target_per_week(self):
        value = self.cleaned_data["target_per_week"]
        if not 1 <= value <= 7:
            raise forms.ValidationError("Цель должна быть от 1 до 7 раз в неделю.")
        return value


class CompletionForm(forms.ModelForm):
    class Meta:
        model = Completion
        fields = ["date", "comment"]
        widgets = {"date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")}

    def __init__(self, *args, habit=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.habit = habit

    def clean_date(self):
        date = self.cleaned_data["date"]
        if date > timezone.localdate():
            raise forms.ValidationError("Нельзя отметить выполнение в будущем.")
        if self.habit and Completion.objects.filter(habit=self.habit, date=date).exists():
            raise forms.ValidationError("На эту дату отметка уже есть.")
        return date


class RegisterForm(UserCreationForm):
    email = forms.EmailField(label="Email", required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Пользователь с таким email уже есть.")
        return email
