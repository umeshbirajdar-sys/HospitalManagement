
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required

from .models import Doctor
from .forms import DoctorForm


# Public Doctors Page
def doctors_list(request):
    doctors = Doctor.objects.filter(
        available=True
    ).order_by('name')

    return render(
        request,
        'doctors/doctors.html',
        {'doctors': doctors}
    )


# Services Page
def services(request):
    return render(request, 'doctors/services.html')


# Manage Doctors
@staff_member_required
def manage_doctors(request):

    doctors = Doctor.objects.all().order_by('name')

    return render(
        request,
        'doctors/manage_doctors.html',
        {'doctors': doctors}
    )


# Add Doctor
@staff_member_required
def add_doctor(request):

    if request.method == 'POST':
        form = DoctorForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Doctor added successfully!'
            )

            return redirect('manage_doctors')

    else:
        form = DoctorForm()

    return render(
        request,
        'doctors/doctor_form.html',
        {
            'form': form,
            'page_title': 'Add New Doctor'
        }
    )


# Edit Doctor
@staff_member_required
def edit_doctor(request, doctor_id):

    doctor = get_object_or_404(
        Doctor,
        id=doctor_id
    )

    if request.method == 'POST':
        form = DoctorForm(
            request.POST,
            request.FILES,
            instance=doctor
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Doctor updated successfully!'
            )

            return redirect('manage_doctors')

    else:
        form = DoctorForm(instance=doctor)

    return render(
        request,
        'doctors/doctor_form.html',
        {
            'form': form,
            'page_title': 'Edit Doctor'
        }
    )


# Delete Doctor
@staff_member_required
def delete_doctor(request, doctor_id):

    doctor = get_object_or_404(
        Doctor,
        id=doctor_id
    )

    if request.method == 'POST':
        doctor.delete()

        messages.success(
            request,
            'Doctor deleted successfully!'
        )

    return redirect('manage_doctors')
