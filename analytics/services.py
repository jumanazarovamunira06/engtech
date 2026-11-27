from calendar import monthrange
from datetime import timedelta

from django.utils import timezone

from chat.models import SessionFeedback, SpeakingSession
from users.models import Profile

from .models import DailyAnalytics


PERIODS = ("daily", "weekly", "monthly")

SKILLS = {
    "grammar": "Grammatika",
    "fluency": "Ravonlik",
    "vocabulary": "So‘z boyligi",
    "pronunciation": "Talaffuz",
}

NO_MISTAKE_TEXTS = (
    "aniq xato topilmadi",
    "mock baholash",
)


def get_period_bounds(period, today):
    # Davr hali tugamagan bo‘lishi mumkin, shuning uchun
    # oldingi davrning xuddi shuncha kuni olinadi.
    if period == "daily":
        start = today
        previous_start = today - timedelta(days=1)

    elif period == "weekly":
        start = today - timedelta(
            days=today.weekday()
        )
        previous_start = start - timedelta(days=7)

    else:
        start = today.replace(day=1)
        previous_start = (
            start - timedelta(days=1)
        ).replace(day=1)

    previous_end = previous_start + (today - start)

    if period == "monthly":
        last_day = monthrange(
            previous_start.year,
            previous_start.month,
        )[1]
        previous_end = min(
            previous_end,
            previous_start.replace(day=last_day),
        )

    return start, previous_start, previous_end


def get_practice_totals(user, start, end):
    # Vaqt sessiyalarning soniyalaridan yig'iladi. DailyAnalytics
    # har sessiyani butun daqiqaga yaxlitlaydi (39 s -> 0 min),
    # shuning uchun qisqa sessiyalar yo'qolib ketardi.
    rows = DailyAnalytics.objects.filter(
        user=user,
        date__range=[start, end],
    )
    # Yakunlanmagan, lekin vaqti saqlangan sessiyalar ham kiradi.
    # Grammatika mashqi alohida bo'lim — umumiy statistikaga kirmaydi.
    sessions = SpeakingSession.objects.filter(
        user=user,
        duration__gt=0,
        started_at__date__range=[start, end],
    ).exclude(session_type="grammar")

    seconds = 0
    speaking_seconds = 0
    days = set()

    for session in sessions:
        seconds += session.duration
        speaking_seconds += session.speaking_duration
        days.add(timezone.localtime(session.started_at).date())

    return {
        "sessions": len(sessions),
        "messages": sum(row.total_messages for row in rows),
        "minutes": round(seconds / 60),
        "speaking_minutes": round(speaking_seconds / 60),
        "xp": sum(row.xp_earned for row in rows),
        "active_days": len(days),
    }


def get_practice_status(current, previous):
    # 1 daqiqadan qisqa sessiyalar 0 daqiqa bo‘lib
    # yoziladi, shunda sessiyalar soni solishtiriladi.
    field = "minutes"

    if not current["minutes"] and not previous["minutes"]:
        field = "sessions"

    if current["sessions"] == 0:
        return "inactive"

    if current[field] >= previous[field] * 1.1:
        return "growing"

    if current[field] <= previous[field] * 0.9:
        return "declining"

    return "stable"


def get_feedbacks(user, start, end):
    return list(
        SessionFeedback.objects.filter(
            session__user=user,
            session__ended_at__date__range=[start, end],
        )
        .exclude(session__session_type="grammar")
        .select_related("session")
        .order_by("session__ended_at", "id")
    )


def get_average_scores(feedbacks):
    if not feedbacks:
        return None

    scores = {}

    for skill in SKILLS:
        values = [
            getattr(feedback, f"{skill}_score")
            for feedback in feedbacks
        ]

        # Talaffuz faqat audio bo'lganda baholanadi; 0 lar
        # "baholanmagan" degani, o'rtachaga qo'shilmaydi
        if skill == "pronunciation":
            values = [value for value in values if value > 0]

        scores[skill] = (
            round(sum(values) / len(values)) if values else None
        )

    return scores


def get_mistakes(feedback):
    mistakes = []

    for mistake in feedback.mistakes.split(";"):
        mistake = mistake.strip()

        if (
            mistake
            and mistake.lower().rstrip(".")
            not in NO_MISTAKE_TEXTS
        ):
            mistakes.append(mistake)

    return mistakes


def get_lesson_retries(user, feedbacks, end):
    # Davr ichida ishlangan darslarning birinchi va
    # oxirgi sessiyasi bahosi solishtiriladi.
    lesson_ids = {
        feedback.session.lesson_id
        for feedback in feedbacks
        if feedback.session.lesson_id is not None
    }

    history = SessionFeedback.objects.filter(
        session__user=user,
        session__lesson_id__in=lesson_ids,
        session__ended_at__date__lte=end,
    ).order_by("session__ended_at", "id")

    scores = {}

    for feedback in history.select_related("session"):
        scores.setdefault(
            feedback.session.lesson_id, []
        ).append(
            feedback.grammar_score
            + feedback.fluency_score
            + feedback.vocabulary_score
            + feedback.pronunciation_score
        )

    retried = [
        lesson_scores
        for lesson_scores in scores.values()
        if len(lesson_scores) > 1
    ]

    improved = [
        lesson_scores
        for lesson_scores in retried
        if lesson_scores[-1] > lesson_scores[0]
    ]

    return len(retried), len(improved)


def get_mistakes_status(
    scores,
    previous_scores,
    retried,
    improved,
):
    if scores is None:
        return "no_data"

    if previous_scores is not None:
        change = (
            scores["grammar"]
            - previous_scores["grammar"]
        )

        if change >= 3:
            return "improving"

        if change <= -3:
            return "worsening"

        return "stable"

    if retried == 0:
        return "no_data"

    if improved * 2 >= retried:
        return "improving"

    return "stable"


def get_recommendations(
    period,
    practice,
    scores,
    weakest_skill,
    mistakes_status,
    elapsed_days,
    daily_goal_minutes,
):
    recommendations = []
    current = practice["current"]
    previous = practice["previous"]

    if practice["status"] == "inactive":
        recommendations.append(
            "Bu davrda hali mashq qilmadingiz. "
            f"Bugun {daily_goal_minutes} daqiqalik "
            "bitta sessiyadan boshlang."
        )

    elif practice["status"] == "declining":
        recommendations.append(
            "Mashg‘ulot vaqti kamaydi: oldin "
            f"{previous['minutes']} daqiqa edi, hozir "
            f"{current['minutes']} daqiqa. Yana bir "
            "sessiya qo‘shing."
        )

    elif practice["status"] == "growing":
        recommendations.append(
            "Mashg‘ulotlaringiz o‘sishda. "
            "Shu sur’atni saqlang."
        )

    if practice["status"] != "inactive":
        remaining = (
            daily_goal_minutes - current["minutes"]
        )

        if period == "daily" and remaining > 0:
            recommendations.append(
                "Kunlik maqsadga yetish uchun yana "
                f"{remaining} daqiqa mashq qiling."
            )

        elif current["active_days"] * 2 < elapsed_days:
            recommendations.append(
                f"{elapsed_days} kundan faqat "
                f"{current['active_days']} kunida mashq "
                "qildingiz. Har kuni qisqa bo‘lsa ham "
                "mashq qilish foydaliroq."
            )

    if mistakes_status == "worsening":
        recommendations.append(
            "Xatolar ko‘paydi. Yangi darsga o‘tishdan "
            "oldin oxirgi darsni qayta ishlang va "
            "tuzatilgan javoblarni takrorlang."
        )

    elif mistakes_status == "improving":
        recommendations.append(
            "Xatolaringizni tuzatyapsiz. "
            "Shunday davom eting."
        )

    elif mistakes_status == "stable":
        recommendations.append(
            "Xatolar darajasi o‘zgarmayapti. Har "
            "sessiyadan keyin xatolar ro‘yxatini "
            "ko‘rib, to‘g‘ri variantini ayting."
        )

    if (
        weakest_skill is not None
        and scores[weakest_skill] < 70
    ):
        recommendations.append(
            "Eng past ko‘rsatkich: "
            f"{SKILLS[weakest_skill]} "
            f"({scores[weakest_skill]}). Keyingi "
            "sessiyalarda shunga ko‘proq e’tibor bering."
        )

    return recommendations


def build_analysis(user, period, today=None):
    if today is None:
        today = timezone.localdate()

    start, previous_start, previous_end = (
        get_period_bounds(period, today)
    )
    elapsed_days = (today - start).days + 1

    profile, created = Profile.objects.get_or_create(
        user=user
    )

    current = get_practice_totals(user, start, today)
    previous = get_practice_totals(
        user,
        previous_start,
        previous_end,
    )

    practice = {
        "status": get_practice_status(
            current,
            previous,
        ),
        "current": current,
        "previous": previous,
    }

    feedbacks = get_feedbacks(user, start, today)
    scores = get_average_scores(feedbacks)
    previous_scores = get_average_scores(
        get_feedbacks(
            user,
            previous_start,
            previous_end,
        )
    )

    weakest_skill = None

    if scores is not None:
        weakest_skill = min(
            (skill for skill in scores if scores[skill] is not None),
            key=scores.get,
        )

    retried, improved = get_lesson_retries(
        user,
        feedbacks,
        today,
    )

    mistakes_status = get_mistakes_status(
        scores,
        previous_scores,
        retried,
        improved,
    )

    recent_mistakes = []

    for feedback in reversed(feedbacks):
        for mistake in get_mistakes(feedback):
            if mistake not in recent_mistakes:
                recent_mistakes.append(mistake)

    return {
        "period": period,
        "start_date": start,
        "end_date": today,
        "practice": practice,
        "scores": scores,
        "previous_scores": previous_scores,
        "weakest_skill": weakest_skill,
        "mistakes": {
            "status": mistakes_status,
            "evaluated_sessions": len(feedbacks),
            "sessions_with_mistakes": sum(
                1
                for feedback in feedbacks
                if get_mistakes(feedback)
            ),
            "retried_lessons": retried,
            "improved_lessons": improved,
            "recent_mistakes": recent_mistakes[:5],
        },
        "recommendations": get_recommendations(
            period,
            practice,
            scores,
            weakest_skill,
            mistakes_status,
            elapsed_days,
            profile.daily_goal_minutes,
        ),
    }


def build_usage(user, period):
    # Grafiklar uchun: har kuni va kunning har soatida
    # qancha vaqt mashq qilingani (sessiya davomiyligidan).
    today = timezone.localdate()

    if period == "weekly":
        start = today - timedelta(days=today.weekday())
        end = start + timedelta(days=6)
    else:
        start = today.replace(day=1)
        end = start.replace(
            day=monthrange(start.year, start.month)[1]
        )

    days = {
        start + timedelta(days=i): {"seconds": 0, "sessions": 0}
        for i in range((end - start).days + 1)
    }
    hours = [{"seconds": 0, "sessions": 0} for _ in range(24)]

    sessions = SpeakingSession.objects.filter(
        user=user,
        duration__gt=0,
        started_at__date__range=[start, end],
    ).exclude(session_type="grammar")

    for session in sessions:
        started = timezone.localtime(session.started_at)

        for item in (days.get(started.date()), hours[started.hour]):
            if item is not None:
                item["seconds"] += session.duration
                item["sessions"] += 1

    def to_minutes(item):
        return {
            "minutes": round(item["seconds"] / 60, 1),
            "sessions": item["sessions"],
        }

    # O'tgan davrning xuddi shuncha kuni bilan solishtirish
    period_start, previous_start, previous_end = get_period_bounds(
        period, today
    )

    return {
        "start": start,
        "end": end,
        "summary": {
            "current": get_practice_totals(user, period_start, today),
            "previous": get_practice_totals(
                user, previous_start, previous_end
            ),
        },
        "days": [
            {"date": day, **to_minutes(item)}
            for day, item in days.items()
        ],
        "hours": [
            {"hour": hour, **to_minutes(item)}
            for hour, item in enumerate(hours)
        ],
    }
