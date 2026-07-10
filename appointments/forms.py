from django import forms
from .models import Appointment


class AppointmentForm(forms.ModelForm):

    class Meta:
        model = Appointment

        fields = [
            "patient_name",
            "email",
            "phone",
            "age",
            "gender",
            "department",
            "doctor",
            "appointment_date",
            "appointment_time",
            "symptoms",
        ]

        widgets = {

            "patient_name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Full Name"
                }
            ),

            "email": forms.EmailInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Email Address"
                }
            ),

            "phone": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Phone Number"
                }
            ),

            "age": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Age"
                }
            ),

            "gender": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "department": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "doctor": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "appointment_date": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date"
                }
            ),

            "appointment_time": forms.TimeInput(
                attrs={
                    "class": "form-control",
                    "type": "time"
                }
            ),

            "symptoms": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 5,
                    "placeholder": "Describe your symptoms"
                }
            ),
        }