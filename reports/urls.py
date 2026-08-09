from django.urls import path
from .views import reports, export_excel


urlpatterns = [

    path(
        "",
        reports,
        name="reports"
    ),

    path(
        "export-excel/",
        export_excel,
        name="export_excel"
    ),

]