from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

from levels.models import Lesson

# Create your models here.




class DailyPractice(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="daily_practices",
    )
    date = models.DateField(
        default=timezone.localdate
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )
    updated_at = models.DateTimeField(
        auto_now_add=True
    )
    
    class Meta:
        ordering = ["-date"]
        constraints = [
            models.UniqueConstraint(
                fields=["user", "date"],
                name="unique_daily_practice_per_user",
            )
        ]


    def __str__(self):
        return f"{self.user.username} - {self.date}"
    

class SpeakingSession(models.Model):

    SESSION_TYPES = [
        ("assessment", "Assessment"),
        ("practice", "Practice"),
        ("grammar", "Grammar"),
    ]

    STATUS_CHOICES = [
        ("active", "Active"),
        ("completed", "Completed"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
    
    daily_practice = models.ForeignKey(
        DailyPractice,
        on_delete=models.CASCADE,
        related_name="sessions",
        null=True,
        blank=True,
    )
    
    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.SET_NULL,
        related_name="sessions",
        null=True,
        blank=True,
    ) 

    title = models.CharField(max_length=255)

    session_type = models.CharField(
        max_length=20,
        choices=SESSION_TYPES,
        default="practice"
    )

    started_at = models.DateTimeField(
        auto_now_add=True
    )

    ended_at = models.DateTimeField(
        null=True,
        blank=True
    )

    duration = models.PositiveIntegerField(
        default=0,
        help_text="Active session duration in seconds (pauses excluded)"
    )

    speaking_duration = models.PositiveIntegerField(
        default=0,
        help_text="Seconds the student was actually speaking"
    )

    turn_count = models.PositiveIntegerField(
        default=0,
        help_text="Number of student answers"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="active"
    )

    def __str__(self):
        return f"{self.user.username} - {self.title}"
    
class Message(models.Model):
    SENDER_CHOICES = (
        ('user', 'User'),
        ('ai', 'AI'),
    )

    MESSAGE_TYPE_CHOICES = (
        ('text', 'Text'),
        ('audio', 'Audio'),
    )

    session = models.ForeignKey(
        SpeakingSession,
        on_delete=models.CASCADE,
        related_name='messages'
    )
    sender = models.CharField(
        max_length=10,
        choices=SENDER_CHOICES
    )
    content = models.TextField(
        blank=True
    )
    audio = models.FileField(
        upload_to='chat_audio/',
        blank=True,
        null=True
    )
    message_type = models.CharField(
        max_length=10,
        choices=MESSAGE_TYPE_CHOICES,
        default='text'
    )
    is_corrected = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.sender}: {self.content[:30]}'
    
class SessionFeedback(models.Model):
    session = models.ForeignKey(
        SpeakingSession,
        on_delete=models.CASCADE,
        related_name="feedbacks"
    )

    grammar_score = models.IntegerField()
    fluency_score = models.IntegerField()
    vocabulary_score = models.IntegerField()
    pronunciation_score = models.IntegerField()

    mistakes = models.TextField(max_length=255)
    suggestions = models.TextField()
    feedback = models.TextField()

    # Darsning bosqichli baholash tafsilotlari (understanding,
    # application, kuchli tomonlar, qayta o'rganish kerak qoidalar...)
    details = models.JSONField(default=dict, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Feedback - Session {self.session.id}"
    
    
