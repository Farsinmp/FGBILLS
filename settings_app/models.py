from django.db import models

class Package(models.Model):

    DEVICE_CHOICES = [
        ("PS5", "PS5"),
        ("BILLIARDS", "Billiards"),
        ("FOOSBALL", "Foosball"),
        ("VR", "VR"),
    ]

    device_type = models.CharField(
        max_length=20,
        choices=DEVICE_CHOICES
    )

    duration = models.PositiveIntegerField(
        help_text="Duration in minutes"
    )

    price = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    def __str__(self):
        if self.duration == 60:
            duration_text = "1 Hour"
        elif self.duration == 120:
            duration_text = "2 Hours"
        elif self.duration == 180:
            duration_text = "3 Hours"
        else:
            duration_text = f"{self.duration} Minutes"

        return f"{self.device_type} - {duration_text}"

class ControllerFee(models.Model):

    players = models.PositiveIntegerField(unique=True)

    fee = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    def __str__(self):
        return f"{self.players} Players - ₹{self.fee}"