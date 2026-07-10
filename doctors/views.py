
from django.shortcuts import render
from .models import Doctor


def doctors_list(request):

    doctors = Doctor.objects.all()

    context = {
        "doctors": doctors
    }

    return render(
        request,
        "doctors/doctors.html",
        context
    )


def doctor_detail(request, id):

    doctor = Doctor.objects.get(id=id)

    context = {
        "doctor": doctor
    }

    return render(
        request,
        "doctors/doctor_detail.html",
        context
    )