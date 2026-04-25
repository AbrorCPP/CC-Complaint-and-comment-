from django import forms
from .models import Review

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment', 'is_anonymous']
        widgets = {
            'comment': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Shikoyat yoki taklifingizni yozing...'}),
            'rating': forms.Select(attrs={'class': 'form-select'}),
        }
