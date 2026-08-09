from django.urls import path
from . import views

urlpatterns = [

    path("", views.settings_home, name="settings"),

    path("packages/", views.package_list, name="package_list"),

    path("packages/add/", views.package_add, name="package_add"),

    path("packages/edit/<int:id>/", views.package_edit, name="package_edit"),

    path("packages/delete/<int:id>/", views.package_delete, name="package_delete"),

    path(
    "controller-fees/",
    views.controller_fee_list,
    name="controller_fee_list"
    ),

    path(
    "controller-fees/add/",
    views.controller_fee_add,
    name="controller_fee_add"
    ),

    path(
    "controller-fees/edit/<int:id>/",
    views.controller_fee_edit,
    name="controller_fee_edit"
    ),

    path(
    "controller-fees/delete/<int:id>/",
    views.controller_fee_delete,
    name="controller_fee_delete"
    ),

]