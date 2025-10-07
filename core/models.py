from django.db import models
from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES =[
        ('freelancer','Freelancer'),
        ('client', 'Client'),
        ('admin', 'Admin'),
    ]
    role =models.CharField( max_length=50, choices=ROLE_CHOICES, default='freelancer')
    def __str__(self):
        return f"{self.username} ({self.role})"
    


# Create your models here.
