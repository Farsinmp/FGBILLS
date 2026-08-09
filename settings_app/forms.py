from django import forms
from .models import Package

class PackageForm(forms.ModelForm):
    class Meta:
        model = Package
        fields = "__all__"

        widgets = {
            "device_type": forms.Select(attrs={"class": "form-select"}),
            "duration": forms.NumberInput(attrs={"class": "form-control"}),
            "price": forms.NumberInput(attrs={"class": "form-control"}),
        }

from .models import ControllerFee

class ControllerFeeForm(forms.ModelForm):

    class Meta:
        model = ControllerFee

        fields = "__all__"

        widgets = {
            "players": forms.NumberInput(
                attrs={"class": "form-control"}
            ),

            "extra_fee": forms.NumberInput(
                attrs={"class": "form-control"}
            ),
        }