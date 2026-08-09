from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Package
from django.shortcuts import render, redirect, get_object_or_404
from .models import Package
from .forms import PackageForm
from .models import ControllerFee
from .forms import ControllerFeeForm
from django.shortcuts import get_object_or_404, redirect


@login_required
def settings_home(request):
    return render(
        request,
        "settings_app/settings_home.html"
    )


@login_required
def package_list(request):
    packages = Package.objects.all().order_by(
        "device_type",
        "duration"
    )

    return render(
        request,
        "settings_app/package_list.html",
        {
            "packages": packages
        }
    )

@login_required
def package_add(request):

    if request.method == "POST":
        form = PackageForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("package_list")

    else:
        form = PackageForm()

    return render(
        request,
        "settings_app/package_form.html",
        {
            "form": form,
            "title": "Add Package"
        }
    )


@login_required
def package_edit(request, id):

    package = get_object_or_404(Package, id=id)

    if request.method == "POST":

        form = PackageForm(request.POST, instance=package)

        if form.is_valid():
            form.save()
            return redirect("package_list")

    else:

        form = PackageForm(instance=package)

    return render(
        request,
        "settings_app/package_form.html",
        {
            "form": form,
            "title": "Edit Package"
        }
    )


@login_required
def package_delete(request, id):

    package = get_object_or_404(Package, id=id)

    package.delete()

    return redirect("package_list")


@login_required
def controller_fee_list(request):

    fees = ControllerFee.objects.all().order_by("players")

    return render(
        request,
        "settings_app/controller_fee_list.html",
        {
            "fees": fees
        }
    )


@login_required
def controller_fee_add(request):

    if request.method == "POST":

        form = ControllerFeeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("controller_fee_list")

    else:

        form = ControllerFeeForm()

    return render(
        request,
        "settings_app/controller_fee_form.html",
        {
            "form": form,
            "title": "Add Controller Fee"
        }
    )


@login_required
def controller_fee_edit(request, id):

    fee = get_object_or_404(
        ControllerFee,
        id=id
    )

    if request.method == "POST":

        form = ControllerFeeForm(
            request.POST,
            instance=fee
        )

        if form.is_valid():
            form.save()
            return redirect("controller_fee_list")

    else:

        form = ControllerFeeForm(
            instance=fee
        )

    return render(
        request,
        "settings_app/controller_fee_form.html",
        {
            "form": form,
            "title": "Edit Controller Fee"
        }
    )


@login_required
def controller_fee_delete(request, id):

    fee = get_object_or_404(
        ControllerFee,
        id=id
    )

    fee.delete()

    return redirect("controller_fee_list")