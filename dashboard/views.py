from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from game_sessions.models import GameSession
from stations.models import Station
from django.db.models import Sum
from django.utils import timezone


@login_required
def dashboard(request):

    stations = Station.objects.filter(is_active=True)

    for station in stations:

       station.current_session = GameSession.objects.filter(
        station=station,
        session_status="Running"
       ).first()

    context = {
        "stations": stations,
        "running": stations.filter(status="Running").count(),
        "available": stations.filter(status="Available").count(),
        "maintenance": stations.filter(status="Maintenance").count(),
    }

    return render(
        request,
        "dashboard/dashboard.html",
        context
    )


@login_required
def dashboard(request):

    stations = Station.objects.filter(is_active=True)

    for station in stations:
        station.current_session = GameSession.objects.filter(
            station=station,
            session_status="Running"
        ).first()

    today = timezone.localdate()

    completed_today = GameSession.objects.filter(
        session_status="Completed",
        end_time__date=today
    )

    cash_total = completed_today.filter(
        payment_method="Cash"
    ).aggregate(
        total=Sum("total_amount")
    )["total"] or 0

    upi_total = completed_today.filter(
        payment_method="UPI"
    ).aggregate(
        total=Sum("total_amount")
    )["total"] or 0

    card_total = completed_today.filter(
        payment_method="Card"
    ).aggregate(
        total=Sum("total_amount")
    )["total"] or 0

    total_sales = cash_total + upi_total + card_total

    context = {

        "stations": stations,

        "running": stations.filter(status="Running").count(),

        "available": stations.filter(status="Available").count(),

        "maintenance": stations.filter(status="Maintenance").count(),

        "cash_total": cash_total,

        "upi_total": upi_total,

        "card_total": card_total,

        "total_sales": total_sales,

        "completed_today": completed_today.count(),

    }

    return render(
        request,
        "dashboard/dashboard.html",
        context
    )