from django.urls import path
from . import views

urlpatterns = [
    path('clinic/<int:pk>/add/', views.add_clinic_review, name='add_clinic_review'),
    path('doctor/<int:pk>/add/', views.add_doctor_review, name='add_doctor_review'),
]
