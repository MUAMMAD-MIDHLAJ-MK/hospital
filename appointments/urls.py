from django.urls import path
from . import views

app_name = "appointments"

urlpatterns = [
    path("", views.appointment_home, name="appointment_home"),
    path("book/", views.book_appointment, name="book_appointment"),
    path("success/", views.appointment_success, name="appointment_success"),
    path("list/", views.appointment_list, name="appointment_list"),
    path("details/", views.appointment_details, name="appointment_details"),
    path("edit/", views.edit_appointment, name="edit_appointment"),
    path("cancel/", views.cancel_appointment, name="cancel_appointment"),
    path("search/", views.search_appointment, name="search_appointment"),
    path("today/", views.today_appointments, name="today_appointments"),
    path("upcoming/", views.upcoming_appointments, name="upcoming_appointments"),
]