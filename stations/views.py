from django.shortcuts import render
from .models import Station

def station_list(request):
    stations = Station.objects.all().order_by("name")

    return render(
        request,
        "stations/station_list.html",
        {
            "stations": stations
        }
    )

from django.shortcuts import render, redirect, get_object_or_404
from .models import Station
from .forms import StationForm


def station_list(request):

    stations = Station.objects.all().order_by("name")

    return render(
        request,
        "stations/station_list.html",
        {
            "stations": stations
        }
    )


def station_add(request):

    if request.method == "POST":

        form = StationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("station_list")

    else:

        form = StationForm()

    return render(
        request,
        "stations/station_form.html",
        {
            "form": form,
            "title": "Add Station"
        }
    )


def station_edit(request, pk):

    station = get_object_or_404(Station, pk=pk)

    if request.method == "POST":

        form = StationForm(
            request.POST,
            instance=station
        )

        if form.is_valid():
            form.save()
            return redirect("station_list")

    else:

        form = StationForm(instance=station)

    return render(
        request,
        "stations/station_form.html",
        {
            "form": form,
            "title": "Edit Station"
        }
    )


def station_delete(request, pk):

    station = get_object_or_404(
        Station,
        pk=pk
    )

    station.delete()

    return redirect("station_list")