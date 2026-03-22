from django.contrib import admin
from django.urls import path
from .import views

urlpatterns = [
    path('pre_doctor/', views.pre_doctor, name='pre_doctor'), 
    path('login_doctor/', views.doctor_login, name='login_doctor'),      
    path('register_doctor/', views.doctor_register, name='register_doctor'),  
    path('doctor_dashboard/', views.doctor_dashboard, name='doctor_dashboard'),  
    path('my_appointments/', views.my_appointment, name='my_appointments'),  
    path('patient_record/', views.patient_record, name='patient_record'),  
    path('prescription/', views.create_prescription, name='prescription'),  
    

]