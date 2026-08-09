from django.db import models

class Station(models.Model):

    DEVICE_CHOICES = [
        ("PS5", "PS5"),
        ("BILLIARDS", "BILLIARDS"),
    ]

    STATUS_CHOICES = [
        ("Available", "Available"),
        ("Running", "Running"),
        ("Maintenance", "Maintenance"),
    ]

    name = models.CharField(max_length=100)

    device_type = models.CharField(
        max_length=20,
        choices=DEVICE_CHOICES
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Available"
    )

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name