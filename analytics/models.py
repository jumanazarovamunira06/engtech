from django.db import models


# Create your models here.

class DailyAnalytics(models.Model):
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    total_sessions = models.IntegerField(default=0)
    total_messages = models.IntegerField(default=0)
    minutes_practiced = models.IntegerField(default=0)
    new_words = models.IntegerField(default=0)
    xp_earned = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        constraints= [
            models.UniqueConstraint(
                fields=['user','date'],
                name='unique_daily_analytics_per_user'
            )
        ]
   

    def __str__(self):
        return f"{self.user.username} - {self.date} at {self.created_at}"
    
    
    
class WeeklyAnalytics(models.Model):
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)

    week_start = models.DateField()
    week_end = models.DateField()

    total_sessions = models.IntegerField(default=0)
    total_messages = models.IntegerField(default=0)
    minutes_practiced = models.IntegerField(default=0)

    new_words = models.IntegerField(default=0)
    xp_earned = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.week_start} / {self.week_end}"
    
    
class MonthlyAnalytics(models.Model):
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)

    month = models.IntegerField()
    year = models.IntegerField()

    total_sessions = models.IntegerField(default=0)
    total_messages = models.IntegerField(default=0)
    minutes_practiced = models.IntegerField(default=0)

    new_words = models.IntegerField(default=0)
    xp_earned = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.month}/{self.year}"