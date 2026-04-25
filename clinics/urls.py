from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('clinic/<int:pk>/', views.clinic_detail, name='clinic_detail'),
    path('doctor/<int:pk>/', views.doctor_detail, name='doctor_detail'),
]
