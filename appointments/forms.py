
from django import forms
from .models import Appointment
from doctors.models import Doctor


class AppointmentForm(forms.ModelForm):

    class Meta:
        model = Appointment

        fields = [
            'name',
            'email',
            'phone',
            'doctor',
            'appointment_date',
            'appointment_time',
            'message',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your full name'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your email'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your phone number'
            }),

            'doctor': forms.Select(attrs={
                'class': 'form-control'
            }),

            'appointment_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'appointment_time': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time'
            }),

            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your message',
                'rows': 4
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        doctors = Doctor.objects.filter(
            available=True
        ).order_by('name')

        self.fields['doctor'].choices = [
            ('', 'Select a Doctor')
        ] + [
            (
                doctor.name,
                f"{doctor.name} - {doctor.specialization}"
            )
            for doctor in doctors
        ]

        self.fields['doctor'].required = True
