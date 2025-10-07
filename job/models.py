from django.db import models
from django.contrib.auth import get_user_model
from django.conf import settings


User = get_user_model()

class Job(models.Model):
    client = models.ForeignKey(User, on_delete=models.CASCADE, related_name='job_projects', null=True, blank=True)
    title = models.CharField(max_length=255)
    description = models.TextField()
    duration = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    skills_required = models.TextField(blank=True, null=True)
    deadline = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.title
# job/models.py
class Proposal(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name="proposals")
    freelancer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    cover_letter = models.TextField()  # text written by freelancer
    bid_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)  # bid money
    status = models.CharField(max_length=20, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.freelancer.username}'s proposal for {self.job.title}"