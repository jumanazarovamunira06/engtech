from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class SpeakingSession(models.Model):
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    level = models.CharField(max_length=50,default='Beginner')
    started_at = models.DateTimeField(auto_now_add=True)

    
    def __str__(self):
        return self.title
    
class Message(models.Model):
    session = models.ForeignKey(SpeakingSession, on_delete=models.CASCADE)
    sender = models.CharField(max_length=255)
    content = models.TextField()
    message_type = models.CharField(max_length=50, choices=[('text', 'Text'), ('audio', 'Audio')], default='text')
    is_corrected = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    
    def __str__(self):
        return self.content[:50]
    
    
class SessionFeedback(models.Model):
    session = models.ForeignKey(SpeakingSession, on_delete=models.CASCADE)
    grammar_score = models.IntegerField()
    fluency_score = models.IntegerField()
    vocabulary_score = models.IntegerField()
    mistakes = models.TextField(max_length=255)
    pronunciation_score = models.IntegerField()
    suggestions = models.TextField()
    feedback = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.feedback[:50]