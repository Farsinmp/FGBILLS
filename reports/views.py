from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.db.models import Sum, Count
from django.utils import timezone
from django.http import HttpResponse

from datetime import datetime, timedelta

from game_sessions.models import GameSession
from expenses.models import Expense


# =========================================================
# REPORTS
# =========================================================

@login_required
def reports(request):

    today = timezone.localdate()

    filter_type = request.GET.get(
        "filter",
        "today"
    )

    start = request.GET.get("start")
    end = request.GET.get("end")

    # =====================================================
    # ALL COMPLETED SESSIONS
    # =====================================================

    completed_sessions = GameSession.objects.filter(
        session_status="Completed"
    )

    # =====================================================
    # FILTER GAME SESSIONS
    # =====================================================

    if filter_type == "today":

        start_datetime = timezone.make_aware(
            datetime.combine(
                today,
                datetime.min.time()
            )
        )

        end_datetime = (
            start_datetime + timedelta(days=1)
        )

        filtered = completed_sessions.filter(
            end_time__gte=start_datetime,
            end_time__lt=end_datetime
        )

    elif filter_type == "week":

        week_start = today - timedelta(
            days=today.weekday()
        )

        start_datetime = timezone.make_aware(
            datetime.combine(
                week_start,
                datetime.min.time()
            )
        )

        end_datetime = timezone.make_aware(
            datetime.combine(
                today + timedelta(days=1),
                datetime.min.time()
            )
        )

        filtered = completed_sessions.filter(
            end_time__gte=start_datetime,
            end_time__lt=end_datetime
        )

    elif filter_type == "month":

        month_start = today.replace(
            day=1
        )

        if today.month == 12:

            next_month = today.replace(
                year=today.year + 1,
                month=1,
                day=1
            )

        else:

            next_month = today.replace(
                month=today.month + 1,
                day=1
            )

        start_datetime = timezone.make_aware(
            datetime.combine(
                month_start,
                datetime.min.time()
            )
        )

        end_datetime = timezone.make_aware(
            datetime.combine(
                next_month,
                datetime.min.time()
            )
        )

        filtered = completed_sessions.filter(
            end_time__gte=start_datetime,
            end_time__lt=end_datetime
        )

    elif filter_type == "year":

        year_start = today.replace(
            month=1,
            day=1
        )

        next_year = year_start.replace(
            year=today.year + 1
        )

        start_datetime = timezone.make_aware(
            datetime.combine(
                year_start,
                datetime.min.time()
            )
        )

        end_datetime = timezone.make_aware(
            datetime.combine(
                next_year,
                datetime.min.time()
            )
        )

        filtered = completed_sessions.filter(
            end_time__gte=start_datetime,
            end_time__lt=end_datetime
        )

    elif filter_type == "custom":

        filtered = completed_sessions

        if start and end:

            start_date = datetime.strptime(
                start,
                "%Y-%m-%d"
            ).date()

            end_date = datetime.strptime(
                end,
                "%Y-%m-%d"
            ).date()

            start_datetime = timezone.make_aware(
                datetime.combine(
                    start_date,
                    datetime.min.time()
                )
            )

            end_datetime = timezone.make_aware(
                datetime.combine(
                    end_date + timedelta(days=1),
                    datetime.min.time()
                )
            )

            filtered = filtered.filter(
                end_time__gte=start_datetime,
                end_time__lt=end_datetime
            )

    else:

        filter_type = "today"

        start_datetime = timezone.make_aware(
            datetime.combine(
                today,
                datetime.min.time()
            )
        )

        end_datetime = (
            start_datetime + timedelta(days=1)
        )

        filtered = completed_sessions.filter(
            end_time__gte=start_datetime,
            end_time__lt=end_datetime
        )

    # =====================================================
    # REVENUE
    # =====================================================

    revenue = filtered.aggregate(
        total=Sum("total_amount")
    )["total"] or 0

    # =====================================================
    # EXPENSE FILTER
    # =====================================================

    if filter_type == "today":

        expense_filtered = Expense.objects.filter(
            date=today
        )

    elif filter_type == "week":

        week_start = today - timedelta(
            days=today.weekday()
        )

        expense_filtered = Expense.objects.filter(
            date__gte=week_start,
            date__lte=today
        )

    elif filter_type == "month":

        expense_filtered = Expense.objects.filter(
            date__year=today.year,
            date__month=today.month
        )

    elif filter_type == "year":

        expense_filtered = Expense.objects.filter(
            date__year=today.year
        )

    elif filter_type == "custom":

        expense_filtered = Expense.objects.all()

        if start and end:

            expense_filtered = expense_filtered.filter(
                date__range=[
                    start,
                    end
                ]
            )

    else:

        expense_filtered = Expense.objects.filter(
            date=today
        )

    # =====================================================
    # EXPENSE TOTAL
    # =====================================================

    expense_total = expense_filtered.aggregate(
        total=Sum("amount")
    )["total"] or 0

    # =====================================================
    # NET PROFIT
    # =====================================================

    net_profit = revenue - expense_total

    # =====================================================
    # SESSION COUNT
    # =====================================================

    sessions_count = filtered.count()

    # =====================================================
    # PAYMENT TOTALS
    # =====================================================

    cash_total = filtered.filter(
        payment_method="Cash"
    ).aggregate(
        total=Sum("total_amount")
    )["total"] or 0

    upi_total = filtered.filter(
        payment_method="UPI"
    ).aggregate(
        total=Sum("total_amount")
    )["total"] or 0

    card_total = filtered.filter(
        payment_method="Card"
    ).aggregate(
        total=Sum("total_amount")
    )["total"] or 0

    # =====================================================
    # TOP STATION
    # =====================================================

    top_station = filtered.values(
        "station__name"
    ).annotate(
        total=Count("id")
    ).order_by(
        "-total"
    ).first()

    # =====================================================
    # TOP PACKAGE
    # =====================================================

    top_package = filtered.values(
        "package__device_type",
        "package__duration"
    ).annotate(
        total=Count("id")
    ).order_by(
        "-total"
    ).first()

    # =====================================================
    # TOP CUSTOMER
    # =====================================================

    top_customer = filtered.values(
        "customer_name"
    ).annotate(
        total=Count("id")
    ).order_by(
        "-total"
    ).first()

    # =====================================================
    # CONTEXT
    # =====================================================

    context = {

        "filter_type": filter_type,

        "start": start,

        "end": end,

        "revenue": revenue,

        "expense_total": expense_total,

        "net_profit": net_profit,

        "sessions_count": sessions_count,

        "cash_total": cash_total,

        "upi_total": upi_total,

        "card_total": card_total,

        "top_station": top_station,

        "top_package": top_package,

        "top_customer": top_customer,
    }

    return render(
        request,
        "reports/reports.html",
        context
    )


# =========================================================
# EXPORT EXCEL
# =========================================================

@login_required
def export_excel(request):

    import openpyxl

    today = timezone.localdate()

    filter_type = request.GET.get(
        "filter",
        "today"
    )

    start = request.GET.get("start")

    end = request.GET.get("end")

    completed_sessions = GameSession.objects.filter(
        session_status="Completed"
    )

    # =====================================================
    # FILTER GAME SESSIONS
    # =====================================================

    if filter_type == "today":

        start_datetime = timezone.make_aware(
            datetime.combine(
                today,
                datetime.min.time()
            )
        )

        end_datetime = (
            start_datetime + timedelta(days=1)
        )

        filtered = completed_sessions.filter(
            end_time__gte=start_datetime,
            end_time__lt=end_datetime
        )

    elif filter_type == "week":

        week_start = today - timedelta(
            days=today.weekday()
        )

        start_datetime = timezone.make_aware(
            datetime.combine(
                week_start,
                datetime.min.time()
            )
        )

        end_datetime = timezone.make_aware(
            datetime.combine(
                today + timedelta(days=1),
                datetime.min.time()
            )
        )

        filtered = completed_sessions.filter(
            end_time__gte=start_datetime,
            end_time__lt=end_datetime
        )

    elif filter_type == "month":

        month_start = today.replace(
            day=1
        )

        if today.month == 12:

            next_month = today.replace(
                year=today.year + 1,
                month=1,
                day=1
            )

        else:

            next_month = today.replace(
                month=today.month + 1,
                day=1
            )

        start_datetime = timezone.make_aware(
            datetime.combine(
                month_start,
                datetime.min.time()
            )
        )

        end_datetime = timezone.make_aware(
            datetime.combine(
                next_month,
                datetime.min.time()
            )
        )

        filtered = completed_sessions.filter(
            end_time__gte=start_datetime,
            end_time__lt=end_datetime
        )

    elif filter_type == "year":

        year_start = today.replace(
            month=1,
            day=1
        )

        next_year = year_start.replace(
            year=today.year + 1
        )

        start_datetime = timezone.make_aware(
            datetime.combine(
                year_start,
                datetime.min.time()
            )
        )

        end_datetime = timezone.make_aware(
            datetime.combine(
                next_year,
                datetime.min.time()
            )
        )

        filtered = completed_sessions.filter(
            end_time__gte=start_datetime,
            end_time__lt=end_datetime
        )

    elif filter_type == "custom":

        filtered = completed_sessions

        if start and end:

            start_date = datetime.strptime(
                start,
                "%Y-%m-%d"
            ).date()

            end_date = datetime.strptime(
                end,
                "%Y-%m-%d"
            ).date()

            start_datetime = timezone.make_aware(
                datetime.combine(
                    start_date,
                    datetime.min.time()
                )
            )

            end_datetime = timezone.make_aware(
                datetime.combine(
                    end_date + timedelta(days=1),
                    datetime.min.time()
                )
            )

            filtered = filtered.filter(
                end_time__gte=start_datetime,
                end_time__lt=end_datetime
            )

    else:

        filtered = completed_sessions.filter(
            end_time__date=today
        )

    # =====================================================
    # CREATE EXCEL
    # =====================================================

    workbook = openpyxl.Workbook()

    sheet = workbook.active

    sheet.title = "FGBILLS Report"

    # =====================================================
    # HEADER
    # =====================================================

    sheet.append([
        "Date",
        "Customer",
        "Station",
        "Device",
        "Duration",
        "Payment Method",
        "Amount"
    ])

    # =====================================================
    # DATA
    # =====================================================

    for session in filtered:

        local_end_time = (
            timezone.localtime(
                session.end_time
            )
            if session.end_time
            else None
        )

        sheet.append([

            local_end_time.strftime(
                "%Y-%m-%d"
            )
            if local_end_time
            else "",

            session.customer_name,

            session.station.name
            if session.station
            else "",

            session.package.device_type
            if session.package
            else "",

            session.package.duration
            if session.package
            else "",

            session.payment_method,

            float(
                session.total_amount or 0
            )
        ])

    # =====================================================
    # DOWNLOAD
    # =====================================================

    response = HttpResponse(
        content_type=(
            "application/"
            "vnd.openxmlformats-officedocument."
            "spreadsheetml.sheet"
        )
    )

    response["Content-Disposition"] = (
        'attachment; '
        'filename="FGBILLS_Report.xlsx"'
    )

    workbook.save(response)

    return response