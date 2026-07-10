from django.db import models

# Create your models here.
from django.db import models


class Department(models.Model):

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Doctor(models.Model):

    GENDER = (
        ("Male", "Male"),
        ("Female", "Female"),
        ("Other", "Other"),
    )

    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name="doctors"
    )

    name = models.CharField(max_length=100)

    qualification = models.CharField(max_length=150)

    specialization = models.CharField(max_length=150)

    experience = models.PositiveIntegerField()

    gender = models.CharField(
        max_length=10,
        choices=GENDER
    )

    email = models.EmailField(unique=True)

    phone = models.CharField(max_length=15)

    image = models.ImageField(
        upload_to="doctors/",
        blank=True,
        null=True
    )

    consultation_fee = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    available = models.BooleanField(default=True)

    about = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name