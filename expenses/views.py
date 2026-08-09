from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.db.models import Sum
from django.utils import timezone
from datetime import timedelta
from django.http import HttpResponse
from .models import Expense
from .forms import ExpenseForm
from expenses.models import Expense

@login_required
def expense_list(request):

    today = timezone.localdate()

    filter_type = request.GET.get(
        "filter",
        "today"
    )

    start = request.GET.get("start")
    end = request.GET.get("end")

    # All expenses
    expenses = Expense.objects.all()

    # ==============================
    # TODAY
    # ==============================

    if filter_type == "today":

        expenses = expenses.filter(
            date=today
        )

    # ==============================
    # WEEK
    # ==============================

    elif filter_type == "week":

        week_start = today - timedelta(
            days=today.weekday()
        )

        expenses = expenses.filter(
            date__gte=week_start,
            date__lte=today
        )

    # ==============================
    # MONTH
    # ==============================

    elif filter_type == "month":

        expenses = expenses.filter(
            date__year=today.year,
            date__month=today.month
        )

    # ==============================
    # YEAR
    # ==============================

    elif filter_type == "year":

        expenses = expenses.filter(
            date__year=today.year
        )

    # ==============================
    # CUSTOM
    # ==============================

    elif filter_type == "custom":

        if start and end:

            expenses = expenses.filter(
                date__range=[
                    start,
                    end
                ]
            )

    else:

        filter_type = "today"

        expenses = expenses.filter(
            date=today
        )

    # ==============================
    # ORDER
    # ==============================

    expenses = expenses.order_by(
        "-date",
        "-id"
    )

    # ==============================
    # TOTAL
    # ==============================

    total_expenses = expenses.aggregate(
        total=Sum("amount")
    )["total"] or 0

    context = {

        "expenses": expenses,

        "total_expenses": total_expenses,

        "filter_type": filter_type,

        "start": start,

        "end": end,

    }

    return render(
        request,
        "expenses/expense_list.html",
        context
    )

@login_required
def expense_add(request):

    if request.method == "POST":

        form = ExpenseForm(request.POST)

        if form.is_valid():

            expense = form.save(commit=False)

            expense.added_by = request.user

            expense.save()

            return redirect("expenses")

    else:

        form = ExpenseForm()

    return render(
        request,
        "expenses/expense_form.html",
        {
            "form": form,
            "title": "Add Expense",
        }
    )

@login_required
def expense_edit(request, pk):

    expense = Expense.objects.get(pk=pk)

    if request.method == "POST":

        form = ExpenseForm(
            request.POST,
            instance=expense
        )

        if form.is_valid():

            form.save()

            return redirect("expenses")

    else:

        form = ExpenseForm(
            instance=expense
        )

    return render(
        request,
        "expenses/expense_form.html",
        {
            "form": form,
            "title": "Edit Expense",
        }
    )


@login_required
def expense_delete(request, pk):

    expense = Expense.objects.get(pk=pk)

    if request.method == "POST":

        expense.delete()

        return redirect("expenses")

    return render(
        request,
        "expenses/expense_delete.html",
        {
            "expense": expense,
        }
    )

@login_required
def export_expenses(request):

    import openpyxl

    today = timezone.localdate()

    filter_type = request.GET.get(
        "filter",
        "today"
    )

    start = request.GET.get("start")
    end = request.GET.get("end")

    expenses = Expense.objects.all()

    # ==============================
    # TODAY
    # ==============================

    if filter_type == "today":

        expenses = expenses.filter(
            date=today
        )

    # ==============================
    # WEEK
    # ==============================

    elif filter_type == "week":

        week_start = today - timedelta(
            days=today.weekday()
        )

        expenses = expenses.filter(
            date__gte=week_start,
            date__lte=today
        )

    # ==============================
    # MONTH
    # ==============================

    elif filter_type == "month":

        expenses = expenses.filter(
            date__year=today.year,
            date__month=today.month
        )

    # ==============================
    # YEAR
    # ==============================

    elif filter_type == "year":

        expenses = expenses.filter(
            date__year=today.year
        )

    # ==============================
    # CUSTOM
    # ==============================

    elif filter_type == "custom":

        if start and end:

            expenses = expenses.filter(
                date__range=[
                    start,
                    end
                ]
            )

    else:

        expenses = expenses.filter(
            date=today
        )

    expenses = expenses.order_by(
        "-date",
        "-id"
    )

    # ==============================
    # CREATE EXCEL
    # ==============================

    workbook = openpyxl.Workbook()

    sheet = workbook.active

    sheet.title = "Expenses"

    # Header

    sheet.append([
        "Date",
        "Category",
        "Description",
        "Payment Method",
        "Amount",
        "Added By"
    ])

    # Data

    for expense in expenses:

        sheet.append([

            expense.date.strftime(
                "%Y-%m-%d"
            ),

            expense.category,

            expense.description,

            expense.payment_method,

            float(
                expense.amount or 0
            ),

            expense.added_by.username
            if expense.added_by
            else ""

        ])

    # Total

    total = expenses.aggregate(
        total=Sum("amount")
    )["total"] or 0

    sheet.append([])

    sheet.append([
        "",
        "",
        "",
        "TOTAL",
        float(total),
        ""
    ])

    # ==============================
    # DOWNLOAD
    # ==============================

    response = HttpResponse(
        content_type=(
            "application/"
            "vnd.openxmlformats-officedocument."
            "spreadsheetml.sheet"
        )
    )

    response["Content-Disposition"] = (
        'attachment; '
        'filename="FGBILLS_Expenses.xlsx"'
    )

    workbook.save(response)

    return response