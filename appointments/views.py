from django.shortcuts import render, redirect
from .forms import AppointmentForm
from .models import Department,Doctor,Appointment
# Appointment Home
def appointment_home(request):
    return render(request, "appointments/index.html")


# Book Appointment
def book_appointment(request):

    if request.method == "POST":

        form = AppointmentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("appointments:appointment_success")

    else:
        form = AppointmentForm()

    return render(
        request,
        "appointments/book_appointment.html",
        {"form": form}
    )


# Appointment Success
def appointment_success(request):
    return render(request, "appointments/appointment_success.html")


# Appointment List
def appointment_list(request):
    return render(request, "appointments/appointment_list.html")


# Appointment Details
def appointment_details(request):
    return render(request, "appointments/appointment_details.html")


# Edit Appointment
def edit_appointment(request):
    return render(request, "appointments/edit_appointment.html")


# Cancel Appointment
def cancel_appointment(request):
    return render(request, "appointments/cancel_appointment.html")


# Search Appointment
def search_appointment(request):
    return render(request, "appointments/search_appointment.html")


# Today's Appointments
def today_appointments(request):
    return render(request, "appointments/today_appointments.html")


# Upcoming Appointments
def upcoming_appointments(request):
    return render(request, "appointments/upcoming_appointments.html")