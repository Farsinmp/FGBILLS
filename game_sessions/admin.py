from django.contrib import admin
from .models import GameSession


@admin.register(GameSession)
class GameSessionAdmin(admin.ModelAdmin):

    list_display = (
        "station",
        "customer_name",
        "package",
        "players",
        "total_amount",
        "payment_status",
        "session_status",
    )

    list_filter = (
        "payment_status",
        "session_status",
    )

    search_fields = (
        "customer_name",
    )