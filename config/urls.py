from django.contrib import admin
from django.urls import path, include

urlpatterns = [

    path(
        "admin/",
        admin.site.urls
    ),

    path(
        "",
        include("accounts.urls")
    ),

    path(
        "dashboard/",
        include("dashboard.urls")
    ),

    path(
    "sessions/",
    include("game_sessions.urls"),
    ),

    path("reports/", include("reports.urls")),

    path(
    "settings/",
    include("settings_app.urls")),

    path("settings/stations/", include("stations.urls")),

    path(
    "expenses/",
    include("expenses.urls")
),

]