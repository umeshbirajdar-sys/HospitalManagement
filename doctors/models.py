
from django.db import models


class Doctor(models.Model):

    SPECIALIZATION_CHOICES = [
        ('Cardiology', 'Cardiology'),
        ('Neurology', 'Neurology'),
        ('Pediatrics', 'Pediatrics'),
        ('Orthopedics', 'Orthopedics'),
        ('Dermatology', 'Dermatology'),
        ('General Medicine', 'General Medicine'),
        ('Gynecology', 'Gynecology'),
        ('Dentistry', 'Dentistry'),
    ]

    name = models.CharField(max_length=100)

    specialization = models.CharField(
        max_length=100,
        choices=SPECIALIZATION_CHOICES
    )

    qualification = models.CharField(max_length=150)

    experience = models.PositiveIntegerField(
        help_text="Experience in years"
    )

    phone = models.CharField(max_length=15)

    email = models.EmailField(unique=True)

    description = models.TextField()

    image = models.ImageField(
        upload_to='doctors/',
        blank=True,
        null=True
    )

    available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.specialization}"
