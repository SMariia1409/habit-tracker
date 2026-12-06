from django.urls import path

from . import views

app_name = "habits"

urlpatterns = [
    path("", views.habit_list, name="list"),
    path("habits/add/", views.habit_create, name="create"),
    path("habits/<int:pk>/", views.habit_detail, name="detail"),
    path("habits/<int:pk>/edit/", views.habit_update, name="update"),
    path("habits/<int:pk>/delete/", views.habit_delete, name="delete"),
    path("habits/<int:pk>/toggle/", views.toggle_today, name="toggle"),
    path("completions/<int:pk>/delete/", views.completion_delete, name="completion_delete"),
]
