from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class ActivityCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    points_value = models.IntegerField(default=10)
    
    def __str__(self):
        return self.name

class Activity(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    )
    
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='activities')
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.ForeignKey(ActivityCategory, on_delete=models.CASCADE)
    date = models.DateField()
    proof_url = models.URLField(blank=True)  # Supabase Storage URL for proof document
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    points_earned = models.IntegerField(default=0)
    skills_gained = models.CharField(max_length=500, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def save(self, *args, **kwargs):
        if self.status == 'approved' and not self.points_earned:
            self.points_earned = self.category.points_value
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.title} - {self.student.username}"