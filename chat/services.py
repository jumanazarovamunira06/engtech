from datetime import timedelta

from django.utils import timezone

from analytics.models import (
    DailyAnalytics,
    WeeklyAnalytics,
    MonthlyAnalytics,
)
from users.models import Profile

from .models import Message, SessionFeedback


def update_session_analytics(session):
    message_count = Message.objects.filter(
        session=session
    ).count()

    session_minutes = session.duration // 60

    xp_amount = (
        10
        + session_minutes
        + message_count
    )

    session_date = session.ended_at.date()

    # Kunlik hisobot
    daily, created = DailyAnalytics.objects.get_or_create(
        user=session.user,
        date=session_date,
    )

    daily.total_sessions += 1
    daily.minutes_practiced += session_minutes
    daily.total_messages += message_count
    daily.xp_earned += xp_amount
    daily.save()

    # Haftalik hisobot
    week_start = session_date - timedelta(
        days=session_date.weekday()
    )
    week_end = week_start + timedelta(days=6)

    weekly, created = WeeklyAnalytics.objects.get_or_create(
        user=session.user,
        week_start=week_start,
        week_end=week_end,
    )

    weekly.total_sessions += 1
    weekly.minutes_practiced += session_minutes
    weekly.total_messages += message_count
    weekly.xp_earned += xp_amount
    weekly.save()

    # Oylik hisobot
    monthly, created = MonthlyAnalytics.objects.get_or_create(
        user=session.user,
        month=session_date.month,
        year=session_date.year,
    )

    monthly.total_sessions += 1
    monthly.minutes_practiced += session_minutes
    monthly.total_messages += message_count
    monthly.xp_earned += xp_amount
    monthly.save()

    # Profile XP, streak va jarima
    profile = Profile.objects.get(
        user=session.user
    )

    today = session_date

    if profile.last_activity_date is None:
        # Birinchi mashg‘ulot
        profile.streak = 1

    elif profile.last_activity_date == today:
        # Shu kun ichida yana sessiya tugatilgan bo‘lsa,
        # streak qayta oshmaydi
        pass

    else:
        missed_days = (
            today - profile.last_activity_date
        ).days - 1

        if missed_days == 0:
            # Foydalanuvchi kecha ham mashq qilgan
            profile.streak += 1

        elif missed_days > 0:
            # Har bir qoldirilgan kun uchun 5 XP jarima
            penalty_xp = missed_days * 5

            profile.xp = max(
                0,
                profile.xp - penalty_xp
            )

            profile.streak = 1

    # Oxirgi faollik sanasi
    profile.last_activity_date = today

    # Yangi sessiya uchun XP
    profile.xp += xp_amount

    profile.save()

    


def create_session_feedback(session):
    SessionFeedback.objects.create(
        session=session,
        grammar_score=80,
        fluency_score=75,
        vocabulary_score=85,
        pronunciation_score=70,
        mistakes="Using incorrect verb tense.",
        suggestions=(
            "Practice speaking every day and "
            "try to use longer sentences."
        ),
        feedback=(
            "Good job! Keep practicing your English."
        ),
    )