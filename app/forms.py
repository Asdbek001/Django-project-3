from django import forms
from .models import Project

class Project(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'owner_name', 'short_info', 'image']