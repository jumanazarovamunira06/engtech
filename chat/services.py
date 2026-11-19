from datetime import timedelta
import mimetypes

from django.db import transaction
from django.utils import timezone

from ai_service.services import (
    evaluate_speaking_session,
    evaluate_staged_lesson,
    evaluate_teacher_lesson,
)
from analytics.models import (
    DailyAnalytics,
    MonthlyAnalytics,
    WeeklyAnalytics,
)
from levels.models import (
    Lesson,
    LessonAnswerAttempt,
    LessonProgress,
    LessonTaskProgress,
)
from levels.lesson_flow import (
    can_finish,
    get_stage_rows,
    is_staged_session,
)
from users.models import Profile

from .models import Message, SessionFeedback


def _save_session_feedback(
    session,
    grammar_score,
    fluency_score,
    vocabulary_score,
    pronunciation_score,
    mistakes,
    suggestions,
    feedback_text,
):
    feedback = (
        SessionFeedback.objects.filter(
            session=session
        )
        .order_by("id")
        .first()
    )

    if feedback is None:
        feedback = SessionFeedback(
            session=session
        )

    feedback.grammar_score = grammar_score
    feedback.fluency_score = fluency_score
    feedback.vocabulary_score = vocabulary_score
    feedback.pronunciation_score = (
        pronunciation_score
    )
    feedback.mistakes = mistakes[:255]
    feedback.suggestions = suggestions
    feedback.feedback = feedback_text
    feedback.save()

    return feedback


@transaction.atomic
def update_session_analytics(session):
    user_message_count = Message.objects.filter(
        session=session,
        sender="user",
    ).count()

    lesson_answer_count = (
        LessonAnswerAttempt.objects.filter(
            session=session
        ).count()
    )

    interaction_count = max(
        user_message_count,
        lesson_answer_count,
    )

    if interaction_count == 0:
        return {
            "xp_earned": 0,
            "interaction_count": 0,
            "minutes_practiced": 0,
        }

    session_minutes = session.duration // 60

    xp_amount = (
        10
        + session_minutes
        + interaction_count
    )

    session_date = timezone.localdate(
        session.ended_at
    )

    daily, created = (
        DailyAnalytics.objects.get_or_create(
            user=session.user,
            date=session_date,
        )
    )

    daily.total_sessions += 1
    daily.minutes_practiced += session_minutes
    daily.total_messages += interaction_count
    daily.xp_earned += xp_amount
    daily.save(
        update_fields=[
            "total_sessions",
            "minutes_practiced",
            "total_messages",
            "xp_earned",
        ]
    )

    week_start = session_date - timedelta(
        days=session_date.weekday()
    )
    week_end = week_start + timedelta(days=6)

    weekly, created = (
        WeeklyAnalytics.objects.get_or_create(
            user=session.user,
            week_start=week_start,
            week_end=week_end,
        )
    )

    weekly.total_sessions += 1
    weekly.minutes_practiced += session_minutes
    weekly.total_messages += interaction_count
    weekly.xp_earned += xp_amount
    weekly.save(
        update_fields=[
            "total_sessions",
            "minutes_practiced",
            "total_messages",
            "xp_earned",
        ]
    )

    monthly, created = (
        MonthlyAnalytics.objects.get_or_create(
            user=session.user,
            month=session_date.month,
            year=session_date.year,
        )
    )

    monthly.total_sessions += 1
    monthly.minutes_practiced += session_minutes
    monthly.total_messages += interaction_count
    monthly.xp_earned += xp_amount
    monthly.save(
        update_fields=[
            "total_sessions",
            "minutes_practiced",
            "total_messages",
            "xp_earned",
        ]
    )

    profile, created = Profile.objects.get_or_create(
        user=session.user
    )

    if profile.last_activity_date is None:
        profile.streak = 1

    elif profile.last_activity_date == session_date:
        pass

    else:
        missed_days = (
            session_date
            - profile.last_activity_date
        ).days - 1

        if missed_days == 0:
            profile.streak += 1

        elif missed_days > 0:
            penalty_xp = missed_days * 5
            profile.xp = max(
                0,
                profile.xp - penalty_xp,
            )
            profile.streak = 1

    profile.last_activity_date = session_date
    profile.xp += xp_amount

    profile.save(
        update_fields=[
            "streak",
            "xp",
            "last_activity_date",
        ]
    )

    return {
        "xp_earned": xp_amount,
        "interaction_count": interaction_count,
        "minutes_practiced": session_minutes,
    }


def _conversation_transcript(session):
    messages = Message.objects.filter(
        session=session
    ).order_by("created_at", "id")

    transcript_parts = []

    for message in messages:
        content = (message.content or "").strip()

        if not content:
            continue

        speaker = (
            "Student"
            if message.sender == "user"
            else "Teacher"
        )

        transcript_parts.append(
            f"{speaker}: {content}"
        )

    return "\n".join(transcript_parts)


def _student_audio_files(session):
    supported_mime_types = {
        "audio/wav",
        "audio/x-wav",
        "audio/mpeg",
        "audio/mp3",
        "audio/aiff",
        "audio/x-aiff",
        "audio/aac",
        "audio/ogg",
        "audio/flac",
    }

    audio_files = []
    total_bytes = 0
    max_total_bytes = 20 * 1024 * 1024

    messages = Message.objects.filter(
        session=session,
        sender="user",
        audio__isnull=False,
    ).exclude(
        audio=""
    ).order_by("created_at", "id")

    for message in messages:
        mime_type, encoding = mimetypes.guess_type(
            message.audio.name
        )

        if mime_type not in supported_mime_types:
            continue

        message.audio.open("rb")

        try:
            data = message.audio.read()
        finally:
            message.audio.close()

        if not data:
            continue

        if total_bytes + len(data) > max_total_bytes:
            break

        audio_files.append(
            {
                "data": data,
                "mime_type": (
                    "audio/wav"
                    if mime_type == "audio/x-wav"
                    else "audio/aiff"
                    if mime_type == "audio/x-aiff"
                    else mime_type
                ),
            }
        )
        total_bytes += len(data)

    return audio_files


@transaction.atomic
def _apply_teacher_lesson_result(
    session,
    result,
):
    task_progress_items = list(
        LessonTaskProgress.objects.filter(
            session=session,
            task__is_active=True,
        )
        .select_related("task")
        .order_by("task__number")
    )

    result_by_number = {
        item["task_number"]: item
        for item in result["tasks"]
    }

    now = timezone.now()

    for task_progress in task_progress_items:
        task_result = result_by_number.get(
            task_progress.task.number
        )

        if task_result is None:
            task_progress.status = "needs_retry"
            task_progress.score = 0
            task_progress.feedback = (
                "Bu task baholash natijasida topilmadi."
            )
            task_progress.completed_at = None
        else:
            task_progress.status = (
                task_result["status"]
            )
            task_progress.score = task_result["score"]
            task_progress.feedback = (
                task_result["feedback"]
            )

            if task_progress.status == "completed":
                task_progress.completed_at = now
                task_progress.turn_count = max(
                    task_progress.turn_count,
                    task_progress.task.minimum_turns,
                )
            else:
                task_progress.completed_at = None

        if task_progress.started_at is None:
            task_progress.started_at = (
                session.started_at
            )

        task_progress.save(
            update_fields=[
                "status",
                "turn_count",
                "score",
                "feedback",
                "started_at",
                "completed_at",
                "updated_at",
            ]
        )

    required_items = [
        item
        for item in task_progress_items
        if item.task.is_required
    ]

    all_required_mastered = (
        bool(required_items)
        and all(
            item.status == "completed"
            and item.score >= 65
            for item in required_items
        )
    )

    return _update_lesson_progress(
        session,
        result["overall_score"],
        all_required_mastered,
    )


def _update_lesson_progress(
    session,
    overall_score,
    all_required_mastered,
):
    now = timezone.now()

    lesson_progress, created = (
        LessonProgress.objects.get_or_create(
            user=session.user,
            lesson=session.lesson,
            defaults={
                "status": "in_progress",
            },
        )
    )

    was_already_mastered = (
        lesson_progress.status == "mastered"
    )

    lesson_progress.best_score = max(
        lesson_progress.best_score,
        overall_score,
    )

    lesson_mastered = (
        overall_score >= 75
        and all_required_mastered
    )

    if lesson_mastered:
        lesson_progress.status = "mastered"
        lesson_progress.mastered_at = now
    elif not was_already_mastered:
        lesson_progress.status = "in_progress"
        lesson_progress.mastered_at = None

    lesson_progress.save(
        update_fields=[
            "best_score",
            "status",
            "mastered_at",
            "updated_at",
        ]
    )

    if lesson_mastered:
        next_lesson = (
            Lesson.objects.filter(
                stage=session.lesson.stage,
                number__gt=session.lesson.number,
                is_active=True,
            )
            .order_by("number")
            .first()
        )

        if next_lesson is not None:
            next_progress, created = (
                LessonProgress.objects.get_or_create(
                    user=session.user,
                    lesson=next_lesson,
                    defaults={
                        "status": "available",
                    },
                )
            )

            if next_progress.status == "locked":
                next_progress.status = "available"
                next_progress.save(
                    update_fields=[
                        "status",
                        "updated_at",
                    ]
                )

    return lesson_progress


def create_teacher_lesson_feedback(session):
    transcript = _conversation_transcript(session)
    audio_files = _student_audio_files(
        session
    )

    student_word_count = sum(
        len((message.content or "").split())
        for message in Message.objects.filter(
            session=session,
            sender="user",
        )
    )

    if (
        student_word_count < 5
        and not audio_files
    ):
        return None

    profile, created = Profile.objects.get_or_create(
        user=session.user
    )

    level = (
        profile.stage.name
        if profile.stage is not None
        else profile.current_stage
    )

    if is_staged_session(session):
        return create_staged_lesson_feedback(
            session,
            level,
            audio_files,
        )

    # Eski tartibdagi (bosqichsiz) sessiyalar uchun
    tasks = [
        {
            "number": task.number,
            "task_type": task.task_type,
            "title": task.title,
            "success_criteria": (
                task.success_criteria
            ),
            "minimum_turns": task.minimum_turns,
        }
        for task in session.lesson.tasks.filter(
            is_active=True
        ).order_by("number")
    ]

    if not tasks:
        return create_legacy_lesson_feedback(
            session
        )

    result = evaluate_teacher_lesson(
        transcript=transcript,
        level=level,
        lesson_title=session.lesson.title,
        objective=session.lesson.objective,
        tasks=tasks,
        audio_files=audio_files,
    )

    _apply_teacher_lesson_result(
        session=session,
        result=result,
    )

    mistakes = result["mistakes"]

    if isinstance(mistakes, list):
        mistakes = "; ".join(mistakes)

    return _save_session_feedback(
        session=session,
        grammar_score=result["grammar_score"],
        fluency_score=result["fluency_score"],
        vocabulary_score=result[
            "vocabulary_score"
        ],
        pronunciation_score=result[
            "pronunciation_score"
        ],
        mistakes=(
            mistakes or "Aniq xato topilmadi."
        ),
        suggestions=result["suggestions"],
        feedback_text=result["feedback"],
    )


# Umumiy ball: talaffuz kirmaydi (audio har doim ham bo'lmaydi)
OVERALL_FIELDS = (
    "understanding_score",
    "application_score",
    "fluency_score",
    "grammar_score",
)


def _stage_blocks(session, rows):
    # Har bir xabar o'zi yozilgan paytdagi bosqichga tegishli
    messages = Message.objects.filter(
        session=session
    ).exclude(content="").order_by("created_at", "id")

    started = [row for row in rows if row.started_at]
    lines = {row.id: [] for row in rows}

    for message in messages:
        owner = None

        for row in started:
            if row.started_at <= message.created_at:
                owner = row

        owner = owner or (started[0] if started else None)

        if owner is not None:
            speaker = (
                "Student"
                if message.sender == "user"
                else "Teacher"
            )
            lines[owner.id].append(
                f"{speaker}: {message.content.strip()}"
            )

    blocks = []

    for row in rows:
        status = (
            row.status
            if row.status in ("completed", "skipped")
            else "not reached"
            if row.status in ("pending", "not_started")
            else "not finished"
        )
        conversation = "\n".join(lines[row.id]) or "(no messages)"
        blocks.append(
            f"--- STAGE: {row.task.task_type} "
            f"({'required' if row.task.is_required else 'optional'}) "
            f"| status: {status} | student answers: {row.turn_count} ---\n"
            f"{conversation}"
        )

    return "\n\n".join(blocks)


def create_staged_lesson_feedback(session, level, audio_files):
    rows = get_stage_rows(session)
    lesson = session.lesson

    result = evaluate_staged_lesson(
        level=level,
        lesson_title=lesson.title,
        objective=lesson.objective,
        grammar_focus=lesson.grammar_focus,
        stage_blocks=_stage_blocks(session, rows),
        audio_files=audio_files,
    )

    stage_results = {
        item["stage"]: item
        for item in result["stages"]
    }

    with transaction.atomic():
        for row in rows:
            item = stage_results.get(row.task.task_type)

            # Faqat haqiqatan javob berilgan, tugagan bosqich baholanadi
            if row.status == "completed" and row.turn_count > 0 and item:
                row.score = item["score"]
                row.feedback = item["feedback"]
            elif row.status == "skipped":
                row.score = 0
                row.feedback = "Bu bosqich kerak bo‘lmagani uchun o‘tkazib yuborildi."
            else:
                row.score = 0
                row.feedback = (
                    "Bu bosqichda baholash uchun javob yo‘q."
                    if row.status == "completed"
                    else "Bu bosqichga yetib kelinmadi."
                )

            row.save(update_fields=["score", "feedback", "updated_at"])

        overall_score = round(
            sum(result[field] for field in OVERALL_FIELDS)
            / len(OVERALL_FIELDS)
        )

        required_done = can_finish(rows) and all(
            row.score >= 65
            for row in rows
            if row.task.is_required
        )

        _update_lesson_progress(
            session,
            overall_score,
            required_done,
        )

    mistakes = "; ".join(
        f"{item['mistake']} → {item['correction']}"
        for item in result["mistakes"]
    )

    feedback = _save_session_feedback(
        session=session,
        grammar_score=result["grammar_score"],
        fluency_score=result["fluency_score"],
        vocabulary_score=result["vocabulary_score"],
        pronunciation_score=result["pronunciation_score"],
        mistakes=mistakes or "Aniq xato topilmadi.",
        suggestions=result["next_lesson_tips"],
        feedback_text=result["feedback"],
    )

    feedback.details = {
        "overall_score": overall_score,
        "understanding_score": result["understanding_score"],
        "application_score": result["application_score"],
        "pronunciation_assessed": bool(audio_files),
        "lesson_complete": can_finish(rows),
        "strengths": result["strengths"],
        "mistakes": result["mistakes"],
        "review_rules": result["review_rules"],
        "next_lesson_tips": result["next_lesson_tips"],
    }
    feedback.save(update_fields=["details"])

    return feedback


def create_legacy_lesson_feedback(session):
    attempts = list(
        LessonAnswerAttempt.objects.filter(
            session=session,
            evaluation_status="completed",
        ).order_by("question__number", "created_at")
    )

    if not attempts:
        return None

    def average(field_name):
        values = [
            getattr(attempt, field_name)
            for attempt in attempts
            if getattr(attempt, field_name) is not None
        ]

        if not values:
            return 0

        return round(sum(values) / len(values))

    mistakes = []
    suggestions = []

    for attempt in attempts:
        for mistake in attempt.mistakes:
            if mistake not in mistakes:
                mistakes.append(mistake)

        text = attempt.suggestions.strip()

        if text and text not in suggestions:
            suggestions.append(text)

    return _save_session_feedback(
        session=session,
        grammar_score=average("grammar_score"),
        fluency_score=average("fluency_score"),
        vocabulary_score=average(
            "vocabulary_score"
        ),
        pronunciation_score=average(
            "pronunciation_score"
        ),
        mistakes=(
            "; ".join(mistakes)
            or "Aniq xato topilmadi."
        ),
        suggestions=(
            " ".join(suggestions)
            or "Mustaqil speaking mashqini davom ettiring."
        ),
        feedback_text=(
            f"{session.lesson.title} darsi yakunlandi. "
            f"{len(attempts)} ta javob baholandi."
        ),
    )


def create_free_session_feedback(session):
    user_messages = Message.objects.filter(
        session=session,
        sender="user",
    ).exclude(
        content=""
    ).order_by("created_at")

    transcript = " ".join(
        message.content.strip()
        for message in user_messages
        if message.content
    ).strip()

    if len(transcript.split()) < 5:
        return None

    profile, created = Profile.objects.get_or_create(
        user=session.user
    )

    level = (
        profile.stage.name
        if profile.stage is not None
        else profile.current_stage
    )

    result = evaluate_speaking_session(
        transcript=transcript,
        level=level,
    )

    mistakes = result["mistakes"]

    if isinstance(mistakes, list):
        mistakes = "; ".join(mistakes)

    return _save_session_feedback(
        session=session,
        grammar_score=result["grammar_score"],
        fluency_score=result["fluency_score"],
        vocabulary_score=result[
            "vocabulary_score"
        ],
        pronunciation_score=result[
            "pronunciation_score"
        ],
        mistakes=mistakes,
        suggestions=result["suggestions"],
        feedback_text=result["feedback"],
    )


def create_session_feedback(session):
    if session.lesson_id is not None:
        return create_teacher_lesson_feedback(
            session
        )

    return create_free_session_feedback(
        session
    )
