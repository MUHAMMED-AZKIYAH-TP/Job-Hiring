# forms.py
from django import forms
from .models import *

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = [
            "title",
            "company",
            "category",
            "job_location",
            "salary_min",
            "salary_max",
            "job_category",
            "experience",
        ]
        widgets = {
            "title": forms.widgets.TextInput(attrs={"class": "form-input w-full"}),
            "company": forms.widgets.Select(attrs={"class": "form-select w-full"}),
            "category": forms.widgets.Select(attrs={"class": "form-select w-full"}),
            "job_location": forms.widgets.Select(attrs={"class": "form-select w-full"}),
            "salary_min": forms.widgets.NumberInput(attrs={"class": "form-input w-full"}),
            "salary_max": forms.widgets.NumberInput(attrs={"class": "form-input w-full"}),
            "job_category": forms.widgets.Select(attrs={"class": "form-select w-full"}),
            "experience": forms.widgets.Select(attrs={"class": "form-select w-full"}),
        }



class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = ['resume', 'cover_letter']
        widgets = {
            "resume": forms.widgets.FileInput(attrs={
                'class': 'block w-full border border-gray-300 rounded-lg shadow-sm p-2'
            }),
            "cover_letter": forms.widgets.Textarea(attrs={
                'class': 'block w-full border border-gray-300 rounded-lg shadow-sm p-2 h-32',
                'placeholder': 'Write your cover letter here...'
            })
        }



