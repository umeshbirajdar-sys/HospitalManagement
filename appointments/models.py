
from django.db import models


class Appointment(models.Model):

    DOCTOR_CHOICES = [
        ('Dr. Rajesh Sharma', 'Dr. Rajesh Sharma - Cardiologist'),
        ('Dr. Priya Patel', 'Dr. Priya Patel - Pediatrician'),
        ('Dr. Amit Kumar', 'Dr. Amit Kumar - Neurologist'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Completed', 'Completed'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    doctor = models.CharField(
        max_length=100,
        choices=DOCTOR_CHOICES
    )

    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    message = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
