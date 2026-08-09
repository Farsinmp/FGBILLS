from django.shortcuts import render
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django import forms
from .forms import UserForm

@login_required
def users(request):

    users = User.objects.all().order_by("username")

    return render(
        request,
        "accounts/users.html",
        {
            "users": users
        }
    )

def login_view(request):

    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect("dashboard")

        return render(
            request,
            "accounts/login.html",
            {
                "error": "Invalid username or password."
            }
        )

    return render(request, "accounts/login.html")


def logout_view(request):
    logout(request)
    return redirect("login")


@login_required
def add_user(request):

    if request.method == "POST":

        form = UserForm(request.POST)

        if form.is_valid():

            user = User.objects.create_user(
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password"],
                first_name=form.cleaned_data["first_name"],
                last_name=form.cleaned_data["last_name"],
                email=form.cleaned_data["email"],
            )

            if form.cleaned_data["role"] == "Admin":
                user.is_staff = True
                user.is_superuser = True
            else:
                user.is_staff = True

            user.save()

            return redirect("users")

    else:

        form = UserForm()

    return render(
        request,
        "accounts/add_user.html",
        {
            "form": form
        }
    )


from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User

@login_required
def edit_user(request, user_id):

    user = get_object_or_404(User, id=user_id)

    if request.method == "POST":

        user.username = request.POST.get("username")
        user.first_name = request.POST.get("first_name")
        user.last_name = request.POST.get("last_name")
        user.email = request.POST.get("email")

        password = request.POST.get("password")

        if password:
            user.set_password(password)

        user.save()

        return redirect("users")

    return render(
        request,
        "accounts/edit_user.html",
        {
            "user_obj": user
        }
    )


from django.contrib import messages

@login_required
def delete_user(request, user_id):

    user = get_object_or_404(User, id=user_id)

    # Prevent deleting yourself
    if user == request.user:
        messages.error(request, "You cannot delete your own account.")
        return redirect("users")

    user.delete()

    messages.success(request, "User deleted successfully.")

    return redirect("users")