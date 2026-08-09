from django.urls import path
from . import views

urlpatterns = [

    path(
        "start/<int:station_id>/",
        views.start_session,
        name="start_session"
    ),

    path(
        "end/<int:session_id>/",
        views.end_session,
        name="end_session"
    ),

    path(
        "extend/<int:session_id>/<int:minutes>/",
        views.extend_session,
        name="extend_session"
    ),

    path(
    "end/<int:session_id>/",
    views.end_session,
    name="end_session"
    ),

    path(
    "history/",
    views.session_history,
    name="session_history"
    ),

]