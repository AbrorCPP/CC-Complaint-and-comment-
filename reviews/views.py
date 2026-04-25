from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Review
from .forms import ReviewForm
from clinics.models import Polyclinic, Doctor

@login_required
def add_clinic_review(request, pk):
    clinic = get_object_or_404(Polyclinic, pk=pk)
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.polyclinic = clinic
            review.save()
            messages.success(request, 'Fikringiz uchun rahmat! Muvaffaqiyatli saqlandi.')
            return redirect('clinic_detail', pk=clinic.pk)
    else:
        form = ReviewForm()
    return render(request, 'reviews/add_review.html', {'form': form, 'target': clinic})

@login_required
def add_doctor_review(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.doctor = doctor
            review.polyclinic = doctor.polyclinic
            review.save()
            messages.success(request, 'Fikringiz uchun rahmat! Muvaffaqiyatli saqlandi.')
            return redirect('doctor_detail', pk=doctor.pk)
    else:
        form = ReviewForm()
    return render(request, 'reviews/add_review.html', {'form': form, 'target': doctor})
