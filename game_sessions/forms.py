from django import forms
from django.forms import ModelChoiceField
from .models import GameSession
from settings_app.models import Package


class PackageChoiceField(ModelChoiceField):

    def label_from_instance(self, obj):
        return f"{obj.duration} Minutes"


class StartSessionForm(forms.ModelForm):

    package = PackageChoiceField(
        queryset=Package.objects.all(),
        widget=forms.Select(attrs={
            "class": "form-select",
            "id": "packageSelect"
        })
    )

    def __init__(self, *args, station=None, **kwargs):
        super().__init__(*args, **kwargs)

        if station:
            self.fields["package"].queryset = Package.objects.filter(
                device_type=station.device_type
            )

    class Meta:
        model = GameSession

        fields = [
            "customer_name",
            "package",
            "players",
        ]

        widgets = {

            "customer_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter Customer Name"
            }),

            "players": forms.Select(
                choices=[
                    (1, "1 Player"),
                    (2, "2 Players"),
                    (3, "3 Players"),
                    (4, "4 Players"),
                ],
                attrs={
                    "class": "form-select",
                    "id": "playerSelect"
                }
            ),
        }