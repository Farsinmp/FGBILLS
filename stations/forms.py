from django import forms
from .models import Station


class StationForm(forms.ModelForm):

    class Meta:
        model = Station

        fields = [
            "name",
            "device_type",
            "status",
            "is_active",
        ]

        widgets = {
            "name": forms.TextInput(
                attrs={"class": "form-control"}
            ),

            "device_type": forms.Select(
                attrs={"class": "form-select"}
            ),

            "status": forms.Select(
                attrs={"class": "form-select"}
            ),

            "is_active": forms.CheckboxInput(
                attrs={"class": "form-check-input"}
            ),
        }