from django import forms
from customers.models import UserProfile

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = [
            "full_name", "phone", "location", "profile_photo", "linkedin_url", "portfolio_url", "github_url",
            "summary", "degree", "institution", "graduation_year", "cgpa", "experience_years", "skills",
            "projects", "certifications", "languages", "preferred_role", "preferred_location",
            "expected_salary", "availability", "resume"
        ]
        exclude = ['user']
        widgets = {
            # Textareas
            'summary': forms.Textarea(attrs={
                'rows': 3, 'class': 'w-full p-2 border rounded',
                'placeholder': 'Write a short professional summary'
            }),
            'skills': forms.Textarea(attrs={
                'rows': 2, 'class': 'w-full p-2 border rounded',
                'placeholder': 'List your skills (comma separated)'
            }),
            'projects': forms.Textarea(attrs={
                'rows': 2, 'class': 'w-full p-2 border rounded',
                'placeholder': 'Mention your notable projects'
            }),
            'certifications': forms.Textarea(attrs={
                'rows': 2, 'class': 'w-full p-2 border rounded',
                'placeholder': 'List any certifications you hold'
            }),

            # TextInputs
            'full_name': forms.TextInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'Enter your full name'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'Enter your phone number'
            }),
            'location': forms.TextInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'City, Country'
            }),
            'linkedin_url': forms.URLInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'LinkedIn profile URL'
            }),
            'portfolio_url': forms.URLInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'Portfolio website URL'
            }),
            'github_url': forms.URLInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'GitHub profile URL'
            }),
            'degree': forms.TextInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'Your degree (e.g., B.Tech in CSE)'
            }),
            'institution': forms.TextInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'Your college/university'
            }),
            'graduation_year': forms.NumberInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'Year of graduation'
            }),
            'cgpa': forms.TextInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'Your CGPA or percentage'
            }),
            'experience_years': forms.NumberInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'Total years of experience'
            }),
            'languages': forms.TextInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'Languages known'
            }),
            'preferred_role': forms.TextInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'e.g., Frontend Developer'
            }),
            'preferred_location': forms.TextInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'Preferred job location'
            }),
            'expected_salary': forms.TextInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'Expected salary (e.g., ₹5,00,000/year)'
            }),
            'availability': forms.TextInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'e.g., Immediate / 1 month notice'
            }),

            # File Inputs
            'profile_photo': forms.FileInput(attrs={
                'class': 'w-full p-2 border rounded file:cursor-pointer',
                'accept': 'image/*',
                'onchange': 'loadPreview(event)',
                'id': 'photo-upload',
            }),
            'resume': forms.FileInput(attrs={
                'class': 'w-full p-2 border rounded file:cursor-pointer',
                'accept': '.pdf,.doc,.docx'
            }),
        }
