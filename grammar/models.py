from django.conf import settings
from django.db import models


class GrammarLevel(models.Model):
    number = models.PositiveSmallIntegerField(unique=True)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["number"]

    def __str__(self):
        return f"Grammar {self.number} - {self.name}"


class GrammarTopic(models.Model):
    level = models.ForeignKey(
        GrammarLevel,
        on_delete=models.CASCADE,
        related_name="topics",
    )
    number = models.PositiveSmallIntegerField()

    # Daraja ichidagi bo'lim (masalan: "Sentence basics")
    section_number = models.PositiveSmallIntegerField(default=1)
    section_title = models.CharField(max_length=150, blank=True)

    title = models.CharField(max_length=150)
    summary = models.CharField(max_length=255, blank=True)

    # Grammatik qolip, masalan: "I am / You are / He is"
    pattern = models.CharField(max_length=255, blank=True)

    # Sodda o'zbekcha tushuntirish (suhbat uslubida)
    explanation = models.TextField()

    # Hayotiy misollar: [{"en": "...", "uz": "...", "situation": "..."}]
    examples = models.JSONField(default=list, blank=True)

    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["level", "number"]
        constraints = [
            models.UniqueConstraint(
                fields=["level", "number"],
                name="unique_grammar_topic_number_per_level",
            )
        ]

    def __str__(self):
        return f"{self.level.name} - {self.title}"


class GrammarPractice(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="grammar_practices",
    )
    topic = models.ForeignKey(
        GrammarTopic,
        on_delete=models.CASCADE,
        related_name="practices",
    )

    # To'g'ri tuzilgan gaplar soni
    correct_count = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "topic"],
                name="unique_grammar_practice_per_user_topic",
            )
        ]

    def __str__(self):
        return f"{self.user} - {self.topic.title}"


class GrammarMessage(models.Model):
    SENDER_CHOICES = (
        ("user", "User"),
        ("ai", "AI"),
    )

    practice = models.ForeignKey(
        GrammarPractice,
        on_delete=models.CASCADE,
        related_name="messages",
    )
    sender = models.CharField(max_length=10, choices=SENDER_CHOICES)
    content = models.TextField()

    # Foydalanuvchi gapi uchun: to'g'ri tuzilganmi
    is_correct = models.BooleanField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at", "id"]

    def __str__(self):
        return f"{self.sender}: {self.content[:30]}"
