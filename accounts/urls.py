from django.urls import path
from . import views

urlpatterns = [
    path("", views.login_view, name="login"),

    path("logout/", views.logout_view, name="logout"),

    path(
    "users/",
    views.users,
    name="users"),

    path(
    "users/add/",
    views.add_user,
    name="add_user"),

    path(
    "edit/<int:user_id>/",
    views.edit_user,
    name="edit_user"),
    
    path(
    "delete/<int:user_id>/",
    views.delete_user,
    name="delete_user"),
]