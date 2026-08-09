from django.db import models
from django.utils import timezone
from datetime import timedelta

from stations.models import Station
from settings_app.models import Package


class GameSession(models.Model):

    PAYMENT_STATUS = [
        ("Pending", "Pending"),
        ("Paid", "Paid"),
    ]

    PAYMENT_METHODS = [
       ("Cash", "Cash"),
       ("UPI", "UPI"),
       ("Card", "Card"),
    ]

    payment_method = models.CharField(
      max_length=20,
      choices=PAYMENT_METHODS,
      blank=True,
      null=True
    )

    SESSION_STATUS = [
        ("Running", "Running"),
        ("Completed", "Completed"),
    ]

    station = models.ForeignKey(
        Station,
        on_delete=models.CASCADE
    )

    customer_name = models.CharField(
        max_length=100
    )

    package = models.ForeignKey(
        Package,
        on_delete=models.PROTECT
    )

    players = models.PositiveSmallIntegerField()

    package_price = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    controller_fee = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        default=0
    )

    total_amount = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    payment_status = models.CharField(
        max_length=20,
        choices=PAYMENT_STATUS,
        default="Pending"
    )

    session_status = models.CharField(
        max_length=20,
        choices=SESSION_STATUS,
        default="Running"
    )

    start_time = models.DateTimeField(
        default=timezone.now
    )

    expected_end_time = models.DateTimeField()

    paused_at = models.DateTimeField(
        null=True,
        blank=True
    )

    remaining_seconds = models.PositiveIntegerField(
        default=0
    )

    end_time = models.DateTimeField(
        null=True,
        blank=True
    )

    def save(self, *args, **kwargs):

        if not self.expected_end_time:

            self.expected_end_time = (
                self.start_time +
                timedelta(minutes=self.package.duration)
            )

        super().save(*args, **kwargs)

    def __str__(self):

        return f"{self.station.name} - {self.customer_name}"