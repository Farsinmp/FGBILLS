from django.contrib import admin
from .models import Expense


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):

    list_display = (
        "date",
        "category",
        "description",
        "amount",
        "payment_method",
        "added_by",
    )

    list_filter = (
        "category",
        "payment_method",
        "date",
    )

    search_fields = (
        "description",
        "category",
        "added_by__username",
    )

    ordering = ("-date",)