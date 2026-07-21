from django.db import models


# Create your models here.


class Profile(models.Model):
    user = models.OneToOneField('auth.User', on_delete=models.CASCADE)
    current_stage = models.CharField(max_length=100, default='Beginner')    
    daily_goal_minutes = models.IntegerField(default=10)
    streak = models.IntegerField(default=1)
    xp = models.IntegerField(default=0)
    native_language = models.CharField(max_length=100, default='Uzbek')
    target_language = models.CharField(max_length=100, default='English')
    created_at = models.DateTimeField(auto_now_add=True)
    last_activity_date = models.DateField(
    null=True,
    blank=True
)
    

    
    
    