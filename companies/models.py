from django.db import models
from user.models import User

class JobApplication(models.Model):
    job = models.ForeignKey("Job", on_delete=models.CASCADE)  
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    resume = models.FileField(upload_to="resumes/", null=True, blank=True)
    cover_letter = models.TextField(blank=True, null=True)
    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'jobapplication_table'
        verbose_name = 'jobapplication'
        verbose_name_plural = 'jobapplications'
        ordering = ['-id']
        unique_together = ('job', 'user')

    def __str__(self):
        return self.user.email




class Category(models.Model):
    name = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='company_logos/', blank=True, null=True)


    class Meta:
        db_table = 'category_table'
        verbose_name = 'category'
        verbose_name_plural = 'categories'
        ordering = ['-id']


    def __str__(self):
        return self.name

class Company(models.Model):
    name = models.CharField(max_length=255)
    logo = models.ImageField(upload_to='company_logos/', blank=True, null=True)


    class Meta:
        db_table = 'company_table'
        verbose_name = 'company'
        verbose_name_plural = 'companies'
        ordering = ['-id']


    def __str__(self):
        return self.name

class JobLocation(models.Model):
    location_name = models.CharField(max_length=100)

    class Meta:
        db_table = 'joblocation_table'
        verbose_name = 'joblocation'
        verbose_name_plural = 'joblocations'
        ordering = ['-id']


    def __str__(self):
        return self.location_name
    
class Skills(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        db_table = 'skill_table'
        verbose_name = 'skill'
        verbose_name_plural = 'skills'
        ordering = ['-id']


    def __str__(self):
        return self.name
    
class Benefit(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        db_table = 'benefit_table'
        verbose_name = 'benefit'
        verbose_name_plural = 'benefits'
        ordering = ['-id']


    def __str__(self):
        return self.name
    
class Education(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        db_table = 'education_table'
        verbose_name = 'education'
        verbose_name_plural = 'educations'
        ordering = ['-id']


    def __str__(self):
        return self.name
    


class Job(models.Model):
    title = models.CharField(max_length=255)
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    job_location = models.ForeignKey(JobLocation, on_delete=models.CASCADE)
    salary_min = models.PositiveIntegerField()
    salary_max = models.PositiveIntegerField()
    job_category = models.CharField(
        max_length=100,
        choices=[
            ("Full Time", "Full Time"),
            ("Part Time", "Part Time"),
            ("Freelance", "Freelance"),
            ("Remote", "Remote"),
        ]
    )
    experience = models.CharField(
        max_length=50,
        choices=[
            ("0-1 Years", "0-1 Years"),
            ("1-2 Years", "1-2 Years"),
            ("2-3 Years", "2-3 Years"),
            ("3-6 Years", "3-6 Years"),
            ("6+ Years", "6+ Years")
        ]
    )

    skills = models.ManyToManyField(Skills, blank=True)
    benefits = models.ManyToManyField(Benefit, blank=True)
    education = models.ManyToManyField(Education, blank=True)
    

    class Meta:
        db_table = 'job_table'
        verbose_name = 'job'
        verbose_name_plural = 'jobs'
        ordering = ['-id']


    def __str__(self):
        return self.title

