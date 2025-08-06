from django.db import models
from user.models import User


class Customer(models.Model):
    user = models.ForeignKey(User , on_delete=models.CASCADE)

    class Meta:
        db_table = 'customer_table'
        verbose_name = 'customer'
        verbose_name_plural = 'customers'
        ordering = ['-id']

    def __str__(self):
        return self.user.email
    
class UserProfile(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    # Personal Info
    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, blank=True)
    location = models.CharField(max_length=100, blank=True)
    profile_photo = models.ImageField(upload_to='profile_photos/', blank=True, null=True)
    linkedin_url = models.URLField(blank=True)
    portfolio_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)

    # Professional Summary
    summary = models.TextField(blank=True)

    # Education
    degree = models.CharField(max_length=100, blank=True)
    institution = models.CharField(max_length=150, blank=True)
    graduation_year = models.PositiveIntegerField(blank=True, null=True)
    cgpa = models.CharField(max_length=10, blank=True)

    # Work Experience
    experience_years = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)

    # Skills, Projects, Languages, Certifications
    skills = models.TextField(blank=True, help_text="Comma-separated skills")
    projects = models.TextField(blank=True, help_text="Brief project descriptions")
    certifications = models.TextField(blank=True)
    languages = models.CharField(max_length=200, blank=True)

    # Job Preferences
    preferred_role = models.CharField(max_length=100, blank=True)
    preferred_location = models.CharField(max_length=100, blank=True)
    expected_salary = models.CharField(max_length=50, blank=True)
    availability = models.CharField(max_length=50, blank=True)

    # Resume
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)

    class Meta:
        db_table = 'userprofile_table'
        verbose_name = 'userprofile'
        verbose_name_plural = 'userprofiles'
        ordering = ['-id']


    def __str__(self):
        return self.customer.user.email