from django.contrib import admin
# from django.urls import path
# from .import views

from django.urls import path
from . import views

urlpatterns = [

    path('', views.landing, name='landing'),  
    path('temp/', views.temp, name='temp'),  
    path('logout/', views.logout_patient, name='logout'),  
    path('patient/', views.p, name='patient'),  
    path('doctor/', views.d, name='doctor'),  
]