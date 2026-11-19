from django.db import models


class RolePlayScenario(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField(
        help_text="Foydalanuvchiga ko‘rinadigan tavsif"
    )
    situation = models.TextField(
        help_text=(
            "AI uchun vaziyat: AI kim, o‘quvchi kim "
            "va suhbat nima haqida"
        )
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title


class RolePlaySession(models.Model):
    session = models.OneToOneField(
        "chat.SpeakingSession",
        on_delete=models.CASCADE,
        related_name="roleplay",
    )
    scenario = models.ForeignKey(
        RolePlayScenario,
        on_delete=models.SET_NULL,
        related_name="sessions",
        null=True,
        blank=True,
    )
    situation = models.TextField()
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return (
            f"{self.session.user.username} - "
            f"{self.session.title}"
        )
