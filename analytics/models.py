from django.core.validators import (
    MaxValueValidator,
    MinValueValidator,
)
from django.db import models
from django.utils import timezone


class DailyAnalytics(models.Model):
    user = models.ForeignKey(
        "auth.User",
        on_delete=models.CASCADE,
    )
    date = models.DateField(
        default=timezone.localdate
    )
    total_sessions = models.PositiveIntegerField(
        default=0
    )
    total_messages = models.PositiveIntegerField(
        default=0
    )
    minutes_practiced = models.PositiveIntegerField(
        default=0
    )
    new_words = models.PositiveIntegerField(
        default=0
    )
    xp_earned = models.PositiveIntegerField(
        default=0
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["-date"]
        constraints = [
            models.UniqueConstraint(
                fields=["user", "date"],
                name=(
                    "unique_daily_analytics_per_user"
                ),
            )
        ]

    def __str__(self):
        return (
            f"{self.user.username} - {self.date}"
        )


class WeeklyAnalytics(models.Model):
    user = models.ForeignKey(
        "auth.User",
        on_delete=models.CASCADE,
    )
    week_start = models.DateField()
    week_end = models.DateField()
    total_sessions = models.PositiveIntegerField(
        default=0
    )
    total_messages = models.PositiveIntegerField(
        default=0
    )
    minutes_practiced = models.PositiveIntegerField(
        default=0
    )
    new_words = models.PositiveIntegerField(
        default=0
    )
    xp_earned = models.PositiveIntegerField(
        default=0
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["-week_start"]
        constraints = [
            models.UniqueConstraint(
                fields=[
                    "user",
                    "week_start",
                    "week_end",
                ],
                name=(
                    "unique_weekly_analytics_per_user"
                ),
            )
        ]

    def __str__(self):
        return (
            f"{self.user.username} - "
            f"{self.week_start} / {self.week_end}"
        )


class MonthlyAnalytics(models.Model):
    user = models.ForeignKey(
        "auth.User",
        on_delete=models.CASCADE,
    )
    month = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(12),
        ]
    )
    year = models.PositiveSmallIntegerField()
    total_sessions = models.PositiveIntegerField(
        default=0
    )
    total_messages = models.PositiveIntegerField(
        default=0
    )
    minutes_practiced = models.PositiveIntegerField(
        default=0
    )
    new_words = models.PositiveIntegerField(
        default=0
    )
    xp_earned = models.PositiveIntegerField(
        default=0
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["-year", "-month"]
        constraints = [
            models.UniqueConstraint(
                fields=["user", "month", "year"],
                name=(
                    "unique_monthly_analytics_per_user"
                ),
            )
        ]

    def __str__(self):
        return (
            f"{self.user.username} - "
            f"{self.month}/{self.year}"
        )