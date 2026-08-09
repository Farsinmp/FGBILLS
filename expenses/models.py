from django.db import models
from django.contrib.auth.models import User


class Expense(models.Model):

    CATEGORY_CHOICES = [
        ("Electricity", "Electricity"),
        ("Rent", "Rent"),
        ("Internet", "Internet"),
        ("Maintenance", "Maintenance"),
        ("Salary", "Salary"),
        ("Equipment", "Equipment"),
        ("Cleaning", "Cleaning"),
        ("Other", "Other"),
    ]

    PAYMENT_CHOICES = [
        ("Cash", "Cash"),
        ("UPI", "UPI"),
        ("Card", "Card"),
        ("Bank", "Bank"),
    ]

    date = models.DateField()

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES
    )

    description = models.CharField(
        max_length=255
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_CHOICES
    )

    added_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.category} - ₹{self.amount}"