
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required

from .forms import AppointmentForm
from .models import Appointment


# Book Appointment
def book_appointment(request):

    if request.method == 'POST':
        form = AppointmentForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Your appointment has been booked successfully!'
            )

            return redirect('book_appointment')

    else:
        form = AppointmentForm()

    return render(
        request,
        'appointments/book_appointment.html',
        {'form': form}
    )


# View All Appointments with Search and Filters
@staff_member_required
def appointment_list(request):

    appointments = Appointment.objects.all().order_by('-created_at')

    # Search by patient name
    search_query = request.GET.get('search', '').strip()

    if search_query:
        appointments = appointments.filter(
            name__icontains=search_query
        )

    # Filter by doctor
    doctor_filter = request.GET.get('doctor', '')

    if doctor_filter:
        appointments = appointments.filter(
            doctor=doctor_filter
        )

    # Filter by status
    status_filter = request.GET.get('status', '')

    if status_filter:
        appointments = appointments.filter(
            status=status_filter
        )

    # Filter by appointment date
    date_filter = request.GET.get('date', '')

    if date_filter:
        appointments = appointments.filter(
            appointment_date=date_filter
        )

    context = {
        'appointments': appointments,
        'search_query': search_query,
        'doctor_filter': doctor_filter,
        'status_filter': status_filter,
        'date_filter': date_filter,
        'doctors': Appointment.DOCTOR_CHOICES,
        'statuses': Appointment.STATUS_CHOICES,
    }

    return render(
        request,
        'appointments/appointment_list.html',
        context
    )


# Update Appointment Status
@staff_member_required
def update_appointment_status(request, appointment_id):

    if request.method == 'POST':

        appointment = get_object_or_404(
            Appointment,
            id=appointment_id
        )

        new_status = request.POST.get('status')

        valid_statuses = [
            'Pending',
            'Confirmed',
            'Completed'
        ]

        if new_status in valid_statuses:

            appointment.status = new_status
            appointment.save()

            messages.success(
                request,
                'Appointment status updated successfully!'
            )

        else:
            messages.error(
                request,
                'Invalid appointment status!'
            )

    return redirect('appointment_list')



# Patient Appointment Cancellation
from django.contrib.auth.decorators import login_required


@login_required
def cancel_patient_appointment(request, appointment_id):

    if request.method == 'POST':

        appointment = get_object_or_404(
            Appointment,
            id=appointment_id,
            email=request.user.email
        )

        if appointment.status == 'Pending':

            appointment.delete()

            messages.success(
                request,
                'Your appointment has been cancelled successfully!'
            )

        else:

            messages.error(
                request,
                'Only pending appointments can be cancelled!'
            )

    return redirect('patient_appointments')
