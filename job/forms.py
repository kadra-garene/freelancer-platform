from django import forms
from .models import Job
from django import forms
from .models import Proposal
class ProjectForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['title', 'description', 'duration', 'category', 'skills_required', 'deadline']
        widgets = {
            'deadline': forms.DateInput(attrs={'type': 'date'}),
            'description': forms.Textarea(attrs={'rows': 4}),
            'skills_required': forms.Textarea(attrs={'rows': 2}),
        }


from django import forms
from .models import Proposal

class ProposalForm(forms.ModelForm):
    class Meta:
        model = Proposal
        fields = ['cover_letter', 'bid_amount']  # both fields

