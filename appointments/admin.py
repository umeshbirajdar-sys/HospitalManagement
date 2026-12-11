
from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'email',
        'phone',
        'doctor',
        'appointment_date',
        'appointment_time',
        'created_at',
    )

    list_filter = ('doctor', 'appointment_date')

    search_fields = ('name', 'email', 'phone')
