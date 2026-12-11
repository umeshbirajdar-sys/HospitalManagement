
from django.urls import path
from . import views

urlpatterns = [

    # Public Pages
    path('', views.doctors_list, name='doctors'),
    path('services/', views.services, name='services'),

    # Doctor Management
    path('manage/', views.manage_doctors, name='manage_doctors'),
    path('add/', views.add_doctor, name='add_doctor'),
    path('edit/<int:doctor_id>/', views.edit_doctor, name='edit_doctor'),
    path('delete/<int:doctor_id>/', views.delete_doctor, name='delete_doctor'),

]
