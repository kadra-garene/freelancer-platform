from django import forms
from .models import Freelancer  # Make sure this matches your model name

class FreelancerProfileForm(forms.ModelForm):
    class Meta:
        model = Freelancer
        fields = ['full_name', 'skills', 'bio', 'profile_picture', 'hourly_rate']
        # Add/remove fields based on your Freelancer model fields
