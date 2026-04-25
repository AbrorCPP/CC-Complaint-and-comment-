from django.contrib import admin
from .models import Polyclinic, Doctor

@admin.register(Polyclinic)
class PolyclinicAdmin(admin.ModelAdmin):
    list_display = ('name', 'region', 'average_rating')
    search_fields = ('name', 'region')

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'specialization', 'polyclinic', 'average_rating')
    list_filter = ('polyclinic', 'specialization')
    search_fields = ('first_name', 'last_name')
