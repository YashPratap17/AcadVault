from django.db import models
from django.contrib.auth import get_user_model
from activities.models import Activity

User = get_user_model()

class Approval(models.Model):
    activity = models.OneToOneField(Activity, on_delete=models.CASCADE, related_name='approval')
    faculty = models.ForeignKey(User, on_delete=models.CASCADE)
    decision = models.CharField(max_length=10, choices=(('approved', 'Approved'), ('rejected', 'Rejected')))
    feedback = models.TextField(blank=True)
    decision_date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.activity.title} - {self.decision}"