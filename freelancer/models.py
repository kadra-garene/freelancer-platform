from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()
class Freelancer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    skills = models.TextField()
    bio = models.TextField(blank=True, null=True)
    profile_picture = models.ImageField(upload_to='freelancers/', blank=True, null=True)
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    def __str__(self):
        return self.full_name

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True)
    location = models.CharField(max_length=100, blank=True)
    
    def __str__(self):
        return f'{self.user.username} Profile'

class Skill(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='skills')
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name

class WorkSample(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='work_samples')
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    file = models.FileField(upload_to='work_samples/', blank=True, null=True)
    link = models.URLField(blank=True)

    def __str__(self):
        return self.title

class Certification(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='certifications')
    name = models.CharField(max_length=255)
    issuing_organization = models.CharField(max_length=255)
    issue_date = models.DateField(blank=True, null=True)
    
    def __str__(self):
        return self.name