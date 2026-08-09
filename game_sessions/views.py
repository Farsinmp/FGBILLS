from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from datetime import timedelta
from settings_app.models import Package
from stations.models import Station
from settings_app.models import ControllerFee
from .forms import StartSessionForm
from .models import GameSession


def start_session(request, station_id):

    station = get_object_or_404(
        Station,
        id=station_id
    )

    if request.method == "POST":

        form = StartSessionForm(
            request.POST,
            station=station
        )

        if form.is_valid():

            session = form.save(commit=False)

            session.station = station

            session.start_time = timezone.now()

            session.package_price = session.package.price

            if session.players == 3:
                session.controller_fee = 50

            elif session.players == 4:
                session.controller_fee = 100

            else:
                session.controller_fee = 0

            session.total_amount = (
                session.package_price +
                session.controller_fee
            )

            session.save()

            station.status = "Running"
            station.save()

            return redirect("dashboard")

    else:

        form = StartSessionForm(
            station=station
        )

    return render(
        request,
        "game_sessions/start_session.html",
        {
            "form": form,
            "station": station,
            "controller_fees": ControllerFee.objects.all().order_by("players"),
        }
    )




def extend_session(request, session_id, minutes):

    session = get_object_or_404(
        GameSession,
        id=session_id
    )

    package = Package.objects.filter(
        device_type=session.package.device_type,
        duration=minutes
    ).first()

    if package:

        session.expected_end_time += timedelta(minutes=minutes)

        session.total_amount += package.price

        session.save()

    return redirect("dashboard")



def end_session(request, session_id):

    session = get_object_or_404(
        GameSession,
        id=session_id
    )

    if request.method == "POST":

        session.payment_method = request.POST.get("payment_method")
        session.payment_status = "Paid"
        session.session_status = "Completed"
        session.end_time = timezone.now()

        session.save()

        session.station.status = "Available"
        session.station.save()

        return redirect("dashboard")

    return render(
        request,
        "game_sessions/end_session.html",
        {
            "session": session
        }
    )

def session_history(request):

    sessions = GameSession.objects.filter(
        session_status="Completed"
    ).order_by("-end_time")

    customer = request.GET.get("customer")
    station = request.GET.get("station")
    payment = request.GET.get("payment")

    if customer:
        sessions = sessions.filter(
            customer_name__icontains=customer
        )

    if station:
        sessions = sessions.filter(
            station_id=station
        )

    if payment:
        sessions = sessions.filter(
            payment_method=payment
        )

    return render(
        request,
        "game_sessions/session_history.html",
        {
            "sessions": sessions,
            "stations": Station.objects.all(),
        }
    )