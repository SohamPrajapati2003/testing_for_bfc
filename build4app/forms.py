from django import forms
from .models import IdeaFormSubmission

class IdeaForm(forms.ModelForm):
    class Meta:
        model = IdeaFormSubmission
        fields = ['name', 'email', 'phone', 'project_type', 'description', 'agree_updates']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 5}),
            'project_type': forms.Select(attrs={'required': True}),
        }
