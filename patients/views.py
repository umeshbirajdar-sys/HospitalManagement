
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.db import transaction

from .forms import PatientRegistrationForm
from .models import PatientProfile
from appointments.models import Appointment
from .forms import PatientUserUpdateForm, PatientProfileUpdateForm

from .forms import (
    PatientRegistrationForm,
    PatientUserUpdateForm,
    PatientProfileUpdateForm
)

# Patient Registration
def patient_register(request):

    if request.method == 'POST':

        form = PatientRegistrationForm(request.POST)

        if form.is_valid():

            with transaction.atomic():

                user = form.save()

                PatientProfile.objects.create(
                    user=user,
                    phone=form.cleaned_data['phone'],
                    date_of_birth=form.cleaned_data['date_of_birth'],
                    address=form.cleaned_data['address']
                )

            messages.success(
                request,
                'Your patient account has been created successfully!'
            )

            return redirect('patient_login')

    else:
        form = PatientRegistrationForm()

    return render(
        request,
        'patients/register.html',
        {'form': form}
    )


# Patient Login
def patient_login(request):

    if request.user.is_authenticated:
        if hasattr(request.user, 'patientprofile'):
            return redirect('patient_dashboard')

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and not user.is_staff:

            if hasattr(user, 'patientprofile'):

                login(request, user)

                messages.success(
                    request,
                    'Login successful!'
                )

                return redirect('patient_dashboard')

        messages.error(
            request,
            'Invalid username or password!'
        )

    return render(request, 'patients/login.html')


# Patient Logout
@login_required
def patient_logout(request):

    if not hasattr(request.user, 'patientprofile'):
        return redirect('home')

    logout(request)

    messages.success(
        request,
        'You have logged out successfully!'
    )

    return redirect('patient_login')


# Patient Dashboard
@login_required
def patient_dashboard(request):

    if not hasattr(request.user, 'patientprofile'):
        return redirect('home')

    patient = request.user.patientprofile

    return render(
        request,
        'patients/dashboard.html',
        {'patient': patient}
    )


# Patient Appointment History
@login_required
def patient_appointments(request):

    if not hasattr(request.user, 'patientprofile'):
        return redirect('home')

    appointments = Appointment.objects.filter(
        email=request.user.email
    ).order_by('-created_at')

    return render(
        request,
        'patients/appointments.html',
        {'appointments': appointments}
    )

@login_required(login_url='patient_login')
def edit_patient_profile(request):

    if not hasattr(request.user, 'patientprofile'):
        return redirect('home')

    patient = request.user.patientprofile

    if request.method == 'POST':

        user_form = PatientUserUpdateForm(
            request.POST,
            instance=request.user
        )

        profile_form = PatientProfileUpdateForm(
            request.POST,
            instance=patient
        )

        if user_form.is_valid() and profile_form.is_valid():

            user_form.save()
            profile_form.save()

            messages.success(
                request,
                'Your profile has been updated successfully!'
            )

            return redirect('patient_dashboard')

    else:

        user_form = PatientUserUpdateForm(instance=request.user)
        profile_form = PatientProfileUpdateForm(instance=patient)

    context = {
        'user_form': user_form,
        'profile_form': profile_form,
    }

    return render(
        request,
        'patients/edit_profile.html',
        context
    )