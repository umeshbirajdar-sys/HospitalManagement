
from django.urls import path
from . import views


urlpatterns = [

    path(
        'register/',
        views.patient_register,
        name='patient_register'
    ),

    path(
        'login/',
        views.patient_login,
        name='patient_login'
    ),

    path(
        'logout/',
        views.patient_logout,
        name='patient_logout'
    ),

    path(
        'dashboard/',
        views.patient_dashboard,
        name='patient_dashboard'
    ),

    
path(
    'appointments/',
    views.patient_appointments,
    name='patient_appointments'
),

path(
    'edit-profile/',
    views.edit_patient_profile,
    name='edit_patient_profile'
),

]
