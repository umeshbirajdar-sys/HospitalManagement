
from django.contrib import admin
from .models import Doctor


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'specialization',
        'qualification',
        'experience',
        'phone',
        'email',
        'available',
    )

    list_filter = (
        'specialization',
        'available',
    )

    search_fields = (
        'name',
        'email',
        'phone',
    )

    list_editable = (
        'available',
    )

    ordering = ('name',)
