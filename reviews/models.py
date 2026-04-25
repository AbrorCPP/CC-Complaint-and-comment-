from django.db import models
from django.conf import settings
from clinics.models import Polyclinic, Doctor

class Review(models.Model):
    RATING_CHOICES = (
        (1, '1 - Yomon'),
        (2, '2 - Qoniqarsiz'),
        (3, '3 - Qoniqarli'),
        (4, '4 - Yaxshi'),
        (5, '5 - A\'lo'),
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reviews', verbose_name="Foydalanuvchi")
    polyclinic = models.ForeignKey(Polyclinic, on_delete=models.CASCADE, related_name='reviews', null=True, blank=True, verbose_name="Poliklinika")
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='reviews', null=True, blank=True, verbose_name="Shifokor")
    
    rating = models.PositiveSmallIntegerField("Baho", choices=RATING_CHOICES)
    comment = models.TextField("Shikoyat yoki taklif matni")
    is_anonymous = models.BooleanField("Anonim", default=True, help_text="Boshqalarga va shifokorga ismingiz ko'rinmaydi")
    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqti")

    def __str__(self):
        target = self.doctor if self.doctor else self.polyclinic
        return f"{self.rating} stars - {target} by {'Anonymous' if self.is_anonymous else self.user}"

    class Meta:
        verbose_name = "Shikoyat/Reyting"
        verbose_name_plural = "Shikoyatlar va Reytinglar"
        ordering = ['-created_at']
