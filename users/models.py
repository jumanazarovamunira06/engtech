from django.db import models

from levels.models import SpeakingStage

# Create your models here.


class Profile(models.Model):
    user = models.OneToOneField('auth.User', on_delete=models.CASCADE)
    current_stage = models.CharField(max_length=100, default='Beginner')  
    stage = models.ForeignKey(
        SpeakingStage,
        on_delete=models.SET_NULL,
        related_name="profiles",
        null=True,
        blank=True,
    )  
    daily_goal_minutes = models.IntegerField(default=10)
    streak = models.PositiveIntegerField(
        default=0
    )
    xp = models.IntegerField(default=0)
    native_language = models.CharField(max_length=100, default='Uzbek')
    target_language = models.CharField(max_length=100, default='English')
    created_at = models.DateTimeField(auto_now_add=True)
    last_activity_date = models.DateField(
    null=True,
    blank=True
)
    
    def __str__(self):
        return self.user.username
    

    
    
class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.email}"