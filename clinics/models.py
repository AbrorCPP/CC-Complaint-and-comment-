from django.db import models
from django.db.models import Avg
from django.conf import settings

class Polyclinic(models.Model):
    name = models.CharField("Poliklinika nomi", max_length=255)
    region = models.CharField("Viloyat/Tuman", max_length=150)
    address = models.TextField("Manzil")
    chief_doctor = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='managed_clinic', verbose_name="Bosh shifokor")
    image = models.ImageField("Rasm", upload_to='clinics/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def average_rating(self):
        avg = self.reviews.aggregate(Avg('rating'))['rating__avg']
        return round(avg, 1) if avg else 0.0

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Poliklinika"
        verbose_name_plural = "Poliklinikalar"

class Doctor(models.Model):
    first_name = models.CharField("Ism", max_length=100)
    last_name = models.CharField("Familiya", max_length=100)
    specialization = models.CharField("Mutaxassisligi", max_length=150)
    polyclinic = models.ForeignKey(Polyclinic, on_delete=models.CASCADE, related_name='doctors', verbose_name="Poliklinika")
    image = models.ImageField("Rasm", upload_to='doctors/', blank=True, null=True)
    
    @property
    def average_rating(self):
        avg = self.reviews.aggregate(Avg('rating'))['rating__avg']
        return round(avg, 1) if avg else 0.0

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.specialization})"

    class Meta:
        verbose_name = "Shifokor"
        verbose_name_plural = "Shifokorlar"
