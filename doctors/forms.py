
from django import forms
from .models import Doctor


class DoctorForm(forms.ModelForm):

    class Meta:
        model = Doctor

        fields = [
            'name',
            'specialization',
            'qualification',
            'experience',
            'phone',
            'email',
            'description',
            'image',
            'available',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter doctor name'
            }),

            'specialization': forms.Select(attrs={
                'class': 'form-select'
            }),

            'qualification': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter qualification'
            }),

            'experience': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Years of experience'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter doctor description'
            }),

            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),

            'available': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }
