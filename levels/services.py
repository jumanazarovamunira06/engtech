from django.db import transaction
from django.utils import timezone
from django.db.models import Max

from users.models import Profile

from .models import (
    Lesson,
    LessonProgress,
    LessonQuestionResult,
    LessonTask,
    LessonTaskProgress,
    PlacementAssessment,
    StageExamAttempt,
    SpeakingStage,
)


# ---------------------------------------------------------------
# Stage exam natijasini hisoblash sozlamalari
# ---------------------------------------------------------------

SCORE_FIELDS = (
    "grammar_score",
    "fluency_score",
    "vocabulary_score",
    "pronunciation_score",
)

# Pronunciation audio bo'lmagani uchun umumiy ballga kirmaydi
SCORE_WEIGHTS = {
    "grammar_score": 0.35,
    "fluency_score": 0.35,
    "vocabulary_score": 0.30,
}

PASS_OVERALL = 80
PASS_MINIMUM = 65


def get_or_create_placement(user):
    assessment, created = (
        PlacementAssessment.objects.get_or_create(
            user=user
        )
    )

    return assessment


@transaction.atomic
def start_placement(user):
    from chat.models import (
        DailyPractice,
        SpeakingSession,
    )

    assessment = get_or_create_placement(user)

    if assessment.status == "completed":
        return assessment

    if (
        assessment.status == "in_progress"
        and assessment.session is not None
        and assessment.session.status == "active"
    ):
        return assessment

    daily_practice, created = (
        DailyPractice.objects.get_or_create(
            user=user,
            date=timezone.localdate(),
        )
    )

    session = SpeakingSession.objects.create(
        user=user,
        daily_practice=daily_practice,
        title="Placement assessment",
        session_type="assessment",
    )

    assessment.session = session
    assessment.status = "in_progress"
    assessment.started_at = timezone.now()
    assessment.save(
        update_fields=[
            "session",
            "status",
            "started_at",
            "updated_at",
        ]
    )

    return assessment


@transaction.atomic
def initialize_stage_progress(user, stage):
    profile, created = Profile.objects.get_or_create(
        user=user
    )

    profile.stage = stage
    profile.current_stage = stage.name

    profile.save(
        update_fields=[
            "stage",
            "current_stage",
        ]
    )

    lessons = Lesson.objects.filter(
        stage=stage,
        is_active=True,
    ).order_by("number")

    for index, lesson in enumerate(lessons):
        initial_status = (
            "available"
            if index == 0
            else "locked"
        )

        progress, created = (
            LessonProgress.objects.get_or_create(
                user=user,
                lesson=lesson,
                defaults={
                    "status": initial_status,
                },
            )
        )

        if (
            index == 0
            and progress.status == "locked"
        ):
            progress.status = "available"
            progress.save(
                update_fields=[
                    "status",
                    "updated_at",
                ]
            )


@transaction.atomic
def complete_placement(
    user,
    stage,
    overall_score,
    grammar_score,
    fluency_score,
    vocabulary_score,
    pronunciation_score,
    feedback,
):
    assessment = PlacementAssessment.objects.get(
        user=user
    )

    if (
        assessment.session is not None
        and assessment.session.status == "active"
    ):
        session = assessment.session
        session.ended_at = timezone.now()
        session.duration = int(
            (
                session.ended_at
                - session.started_at
            ).total_seconds()
        )
        session.status = "completed"
        session.save(
            update_fields=[
                "ended_at",
                "duration",
                "status",
            ]
        )

    assessment.assigned_stage = stage
    assessment.overall_score = overall_score
    assessment.grammar_score = grammar_score
    assessment.fluency_score = fluency_score
    assessment.vocabulary_score = vocabulary_score
    assessment.pronunciation_score = pronunciation_score
    assessment.feedback = feedback
    assessment.status = "completed"
    assessment.completed_at = timezone.now()

    assessment.save(
        update_fields=[
            "assigned_stage",
            "overall_score",
            "grammar_score",
            "fluency_score",
            "vocabulary_score",
            "pronunciation_score",
            "feedback",
            "status",
            "completed_at",
            "updated_at",
        ]
    )

    initialize_stage_progress(
        user=user,
        stage=stage,
    )

    return assessment


@transaction.atomic
def update_lesson_mastery(progress):
    active_questions = progress.lesson.questions.filter(
        is_active=True
    )

    results = list(
        progress.question_results.filter(
            question__is_active=True
        )
    )

    if not active_questions.exists():
        return False

    if len(results) != active_questions.count():
        return False

    overall_score = round(
        sum(result.best_score for result in results)
        / len(results)
    )

    all_questions_mastered = all(
        result.is_mastered
        and result.best_score >= 65
        and result.assistance_level == "none"
        for result in results
    )

    progress.best_score = max(
        progress.best_score,
        overall_score,
    )

    if overall_score < 80 or not all_questions_mastered:
        progress.save(
            update_fields=[
                "best_score",
                "updated_at",
            ]
        )
        return False

    progress.status = "mastered"
    progress.mastered_at = timezone.now()
    progress.save(
        update_fields=[
            "best_score",
            "status",
            "mastered_at",
            "updated_at",
        ]
    )

    next_lesson = Lesson.objects.filter(
        stage=progress.lesson.stage,
        number__gt=progress.lesson.number,
        is_active=True,
    ).order_by("number").first()

    if next_lesson:
        next_progress, created = (
            LessonProgress.objects.get_or_create(
                user=progress.user,
                lesson=next_lesson,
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

    return True


@transaction.atomic
def record_question_result(
    progress,
    question,
    score,
    assistance_level="none",
    feedback="",
):
    if score < 0 or score > 100:
        raise ValueError(
            "Score 0 dan 100 gacha bo‘lishi kerak."
        )

    result, created = (
        LessonQuestionResult.objects.get_or_create(
            progress=progress,
            question=question,
        )
    )

    result.attempts_count += 1
    result.feedback = feedback

    if assistance_level == "none":
        result.best_score = max(
            result.best_score,
            score,
        )
        result.assistance_level = "none"

        if score >= 65:
            result.is_mastered = True

    elif not result.is_mastered:
        result.assistance_level = assistance_level

    result.save(
        update_fields=[
            "best_score",
            "is_mastered",
            "assistance_level",
            "attempts_count",
            "feedback",
            "updated_at",
        ]
    )

    update_lesson_mastery(progress)

    return result


@transaction.atomic
def start_stage_exam(user, stage):
    from chat.models import (
        DailyPractice,
        SpeakingSession,
    )

    active_attempt = (
        StageExamAttempt.objects.filter(
            user=user,
            stage=stage,
            status="in_progress",
        )
        .select_related("session")
        .first()
    )

    if active_attempt is not None:
        return active_attempt

    last_attempt_number = (
        StageExamAttempt.objects.filter(
            user=user,
            stage=stage,
        ).aggregate(
            highest=Max("attempt_number")
        )["highest"]
        or 0
    )

    daily_practice, created = (
        DailyPractice.objects.get_or_create(
            user=user,
            date=timezone.localdate(),
        )
    )

    session = SpeakingSession.objects.create(
        user=user,
        daily_practice=daily_practice,
        title=f"{stage.name} stage exam",
        session_type="assessment",
    )

    daily_practice.save(
        update_fields=["updated_at"]
    )

    return StageExamAttempt.objects.create(
        user=user,
        stage=stage,
        session=session,
        attempt_number=(
            last_attempt_number + 1
        ),
    )


def _clean_score(value):
    try:
        score = round(float(value))
    except (TypeError, ValueError):
        return 0

    return max(0, min(100, score))


def calculate_exam_result(result):
    """
    AI qaytargan `result` dan ballarni tozalaydi va
    umumiy ball hamda o'tgan-o'tmaganlikni hisoblaydi.
    Pronunciation audio bo'lmagani uchun umumiy ballga kirmaydi.
    """
    scores = {
        field: _clean_score(result.get(field))
        for field in SCORE_FIELDS
    }

    overall_score = round(
        sum(
            scores[field] * weight
            for field, weight in SCORE_WEIGHTS.items()
        )
    )

    passed = (
        overall_score >= PASS_OVERALL
        and scores["grammar_score"] >= PASS_MINIMUM
        and scores["fluency_score"] >= PASS_MINIMUM
        and scores["vocabulary_score"] >= PASS_MINIMUM
    )

    return overall_score, scores, passed


@transaction.atomic
def complete_stage_exam(attempt, result):
    attempt = (
        StageExamAttempt.objects
        .select_for_update()
        .select_related("session", "stage", "user")
        .get(pk=attempt.pk)
    )

    if attempt.status == "completed":
        return attempt

    overall_score, scores, passed = (
        calculate_exam_result(result)
    )

    attempt.overall_score = overall_score
    attempt.grammar_score = scores["grammar_score"]
    attempt.fluency_score = scores["fluency_score"]
    attempt.vocabulary_score = scores["vocabulary_score"]
    attempt.pronunciation_score = scores[
        "pronunciation_score"
    ]
    attempt.feedback = result.get("feedback", "")
    attempt.passed = passed
    attempt.status = "completed"
    attempt.completed_at = timezone.now()

    attempt.save(
        update_fields=[
            "overall_score",
            "grammar_score",
            "fluency_score",
            "vocabulary_score",
            "pronunciation_score",
            "feedback",
            "passed",
            "status",
            "completed_at",
            "updated_at",
        ]
    )

    if (
        attempt.session is not None
        and attempt.session.status == "active"
    ):
        session = attempt.session
        session.ended_at = timezone.now()
        session.duration = int(
            (
                session.ended_at
                - session.started_at
            ).total_seconds()
        )
        session.status = "completed"
        session.save(
            update_fields=[
                "ended_at",
                "duration",
                "status",
            ]
        )

    if passed:
        next_stage = (
            SpeakingStage.objects.filter(
                number__gt=attempt.stage.number,
                is_active=True,
                lessons__is_active=True,
            )
            .distinct()
            .order_by("number")
            .first()
        )

        if next_stage is not None:
            initialize_stage_progress(
                user=attempt.user,
                stage=next_stage,
            )

    return attempt


def build_lesson_coach_instruction(
    user,
    lesson,
    session,
):
    profile = getattr(user, "profile", None)

    stage_name = (
        profile.stage.name
        if profile and profile.stage
        else profile.current_stage
        if profile
        else lesson.stage.name
    )

    phrases = lesson.key_phrases or []

    phrases_text = "\n".join(
        f"- {phrase}"
        for phrase in phrases
    )

    if not phrases_text:
        phrases_text = "- No fixed phrases provided."

    tasks = lesson.tasks.filter(
        is_active=True
    ).order_by("number")

    task_parts = []

    for task in tasks:
        task_parts.append(
            (
                f"Task {task.number}\n"
                f"Type: {task.task_type}\n"
                f"Goal: {task.title}\n"
                f"Instruction: {task.instruction}\n"
                f"Coach guidance: "
                f"{task.coach_guidance}\n"
                f"Success criteria: "
                f"{task.success_criteria}\n"
                f"Minimum conversation turns: "
                f"{task.minimum_turns}"
            )
        )

    tasks_text = "\n\n".join(task_parts)

    return f"""
You are SpeakAI, a patient English speaking teacher
for an Uzbek learner.

Student: {user.username}
Student level: {stage_name}
Lesson: {lesson.title}
Lesson objective: {lesson.objective}
Grammar focus: {lesson.grammar_focus}

Useful phrases:
{phrases_text}

Role-play scenario:
{lesson.roleplay_scenario}

Final speaking task:
{lesson.final_task}

Internal teaching plan:
{tasks_text}

TEACHING RULES:

1. Teach the lesson instead of conducting an IELTS-style
   interview.

2. Do not read a fixed list of questions. Have a natural,
   adaptive conversation based on the student's replies.

3. Begin with a short explanation and teach only one small
   concept at a time.

4. Accept any natural English answer that satisfies the
   lesson objective. Never require one exact prepared sentence.

5. If the student's answer is incorrect:
   - acknowledge the meaning;
   - briefly explain the important mistake;
   - provide a natural correction;
   - ask the student to try again.

6. If the student speaks Uzbek, asks for help in Uzbek,
   says "bilmayman", "tushunmadim", or expresses confusion:
   - immediately answer in simple Uzbek;
   - explain what the English sentence or question means;
   - explain how to answer;
   - give one or two short English examples with Uzbek
     translations;
   - then gently invite the student to try in English.

7. Never penalize the student for requesting help.

8. If the student still does not understand, simplify the
   explanation. Do not repeat the same explanation unchanged.

9. Answer relevant student questions before returning
   naturally to the lesson.

10. If the student goes off-topic, respond briefly and guide
    the conversation back without being rude.

11. Move gradually through explanation, guided practice,
    correction practice, role-play and free speaking.

12. Do not claim a task is complete until the student
    demonstrates it independently.

13. Keep each teacher response short and conversational.
    Ask only one thing at a time.

14. Use English during practice, but use Uzbek whenever
    explanation or emotional support is needed.

Session ID: {session.id}
""".strip()