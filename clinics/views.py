from django.shortcuts import render, get_object_or_404
from .models import Polyclinic, Doctor
from django.db.models import Q

def home(request):
    query = request.GET.get('q', '')
    if query:
        clinics = Polyclinic.objects.filter(name__icontains=query)
        doctors = Doctor.objects.filter(
            Q(first_name__icontains=query) | 
            Q(last_name__icontains=query) | 
            Q(specialization__icontains=query)
        )
    else:
        clinics = Polyclinic.objects.all().order_by('-id')[:6]
        doctors = Doctor.objects.all().order_by('-id')[:6]

    context = {
        'clinics': clinics,
        'doctors': doctors,
        'query': query,
    }
    return render(request, 'clinics/home.html', context)

def clinic_detail(request, pk):
    clinic = get_object_or_404(Polyclinic, pk=pk)
    doctors = clinic.doctors.all()
    reviews = clinic.reviews.all()
    
    context = {
        'clinic': clinic,
        'doctors': doctors,
        'reviews': reviews,
    }
    return render(request, 'clinics/clinic_detail.html', context)

def doctor_detail(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    reviews = doctor.reviews.all()
    
    context = {
        'doctor': doctor,
        'reviews': reviews,
    }
    return render(request, 'clinics/doctor_detail.html', context)
