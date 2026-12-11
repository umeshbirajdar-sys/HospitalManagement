
from django.urls import path
from . import views

urlpatterns = [

    # Book Appointment
    path(
        'book/',
        views.book_appointment,
        name='book_appointment'
    ),

    # View All Appointments
    path(
        'list/',
        views.appointment_list,
        name='appointment_list'
    ),

    # Update Appointment Status
    path(
        'update-status/<int:appointment_id>/',
        views.update_appointment_status,
        name='update_appointment_status'
    ),


path(
    'cancel-patient/<int:appointment_id>/',
    views.cancel_patient_appointment,
    name='cancel_patient_appointment'
),


]
