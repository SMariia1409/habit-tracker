from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("habits.account_urls")),
    path("", include("habits.urls")),
]
