from django.urls import path
from . import views

urlpatterns = [

    path(
        "",
        views.station_list,
        name="station_list"
    ),

    path(
        "add/",
        views.station_add,
        name="station_add"
    ),

    path(
        "<int:pk>/edit/",
        views.station_edit,
        name="station_edit"
    ),

    path(
        "<int:pk>/delete/",
        views.station_delete,
        name="station_delete"
    ),

]