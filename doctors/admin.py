from django.contrib import admin
from .models import Department, Doctor


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):

    list_display = ("id", "name")

    search_fields = ("name",)


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "department",
        "specialization",
        "experience",
        "phone",
        "available",
    )

    list_filter = (
        "department",
        "available",
    )

    search_fields = (
        "name",
        "specialization",
        "email",
    )