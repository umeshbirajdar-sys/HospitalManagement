
from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required

from doctors.models import Doctor
from appointments.models import Appointment
from patients.models import PatientProfile
from contact.models import ContactMessage


def home(request):
    return render(request, 'core/index.html')


def about(request):
    return render(request, 'core/about.html')


@staff_member_required
def admin_dashboard(request):

    total_doctors = Doctor.objects.count()

    total_patients = PatientProfile.objects.count()

    total_appointments = Appointment.objects.count()

    total_messages = ContactMessage.objects.count()

    pending_appointments = Appointment.objects.filter(
        status='Pending'
    ).count()

    confirmed_appointments = Appointment.objects.filter(
        status='Confirmed'
    ).count()

    completed_appointments = Appointment.objects.filter(
        status='Completed'
    ).count()

    context = {
        'total_doctors': total_doctors,
        'total_patients': total_patients,
        'total_appointments': total_appointments,
        'total_messages': total_messages,
        'pending_appointments': pending_appointments,
        'confirmed_appointments': confirmed_appointments,
        'completed_appointments': completed_appointments,
    }

    return render(request, 'core/admin_dashboard.html', context)
