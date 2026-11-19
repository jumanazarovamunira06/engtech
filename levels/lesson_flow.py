"""
Dars bosqichlarini boshqaradigan yagona joy.

Tartib: explanation -> guided_practice -> correction ->
free_speaking -> final_check.

AI ustoz bosqich tugaganini faqat `update_lesson_stage` tool orqali
TAKLIF qiladi. Qaror shu yerda qabul qilinadi: majburiy bosqichni
o'tkazib bo'lmaydi, kam javob bilan bosqich yopilmaydi. AI signal
bermasa ham bosqich `max_turns` javobdan keyin avtomatik o'tadi.
"""
import re

from django.db import transaction
from django.utils import timezone

from .models import LessonTaskProgress


STAGE_ORDER = (
    "explanation",
    "guided_practice",
    "correction",
    "free_speaking",
    "final_check",
)

# Javoblar soni: yordam so'rovlari ("tushunmadim") hisoblanmaydi
STAGE_RULES = {
    "explanation": {"min_turns": 1, "max_turns": 3},
    "guided_practice": {"min_turns": 1, "max_turns": 2},
    "correction": {"min_turns": 1, "max_turns": 2},
    "free_speaking": {"min_turns": 2, "max_turns": 4},
    "final_check": {"min_turns": 2, "max_turns": 3},
}

STAGE_TOOL_NAME = "update_lesson_stage"

HELP_PATTERN = re.compile(
    r"(^|\s)(bilmayman|tushunmadim|tushunmayapman|yordam|"
    r"qanday javob|nima degani)(\s|$|[.,!?])",
    re.IGNORECASE,
)


def is_help_request(text):
    return bool(HELP_PATTERN.search(text or ""))


def get_stage_rows(session, for_update=False):
    rows = LessonTaskProgress.objects.filter(
        session=session,
        task__is_active=True,
        task__task_type__in=STAGE_ORDER,
    ).select_related("task").order_by("task__number")

    if for_update:
        rows = rows.select_for_update(of=("self",))

    return list(rows)


def is_staged_session(session):
    # Yangi tartibdagi sessiyada final_check bosqichi bo'ladi.
    # Eski sessiyalar eski baholash yo'li bilan qoladi.
    return LessonTaskProgress.objects.filter(
        session=session,
        task__task_type="final_check",
    ).exists()


def _current(rows):
    return next(
        (row for row in rows if row.status == "in_progress"),
        None,
    )


def _start_next(rows, now):
    for row in rows:
        if row.status in ("pending", "not_started"):
            row.status = "in_progress"
            row.started_at = row.started_at or now
            row.save(update_fields=["status", "started_at", "updated_at"])
            return row

    return None


def _close(row, status, now):
    row.status = status
    row.completed_at = now
    row.save(update_fields=["status", "completed_at", "updated_at"])


def can_finish(rows):
    return bool(rows) and all(
        row.status == "completed"
        for row in rows
        if row.task.is_required
    )


@transaction.atomic
def start_flow(session):
    """Dars boshlanganda (yoki ulanish uzilib qayta boshlanganda)."""
    rows = get_stage_rows(session, for_update=True)

    if _current(rows) is None:
        _start_next(rows, timezone.now())

    return build_state(session, rows, changed=True)


@transaction.atomic
def register_student_turn(session, transcript):
    rows = get_stage_rows(session, for_update=True)
    current = _current(rows)

    if current is None or is_help_request(transcript):
        return build_state(session, rows)

    current.turn_count += 1
    current.save(update_fields=["turn_count", "updated_at"])

    rule = STAGE_RULES[current.task.task_type]

    if current.turn_count < rule["max_turns"]:
        return build_state(session, rows)

    # AI signal bermadi, lekin bosqich uchun yetarli javob bor
    now = timezone.now()
    _close(current, "completed", now)
    _start_next(rows, now)

    return build_state(session, rows, changed=True)


@transaction.atomic
def apply_stage_signal(session, stage, status):
    rows = get_stage_rows(session, for_update=True)
    current = _current(rows)

    if current is None:
        return build_state(
            session,
            rows,
            accepted=False,
            message="All lesson stages are already finished.",
        )

    stage_type = current.task.task_type
    rule = STAGE_RULES[stage_type]

    if stage != stage_type:
        message = (
            f"Rejected: the current stage is '{stage_type}', "
            f"not '{stage}'. Continue the current stage."
        )
    elif status == "skipped" and current.task.is_required:
        message = (
            f"Rejected: '{stage_type}' is required and cannot be "
            "skipped. Continue this stage."
        )
    elif status == "completed" and current.turn_count < rule["min_turns"]:
        message = (
            f"Rejected: '{stage_type}' needs at least "
            f"{rule['min_turns']} student answer(s); it has "
            f"{current.turn_count}. Continue this stage."
        )
    elif status not in ("completed", "skipped"):
        message = "Rejected: status must be completed or skipped."
    else:
        now = timezone.now()
        _close(current, status, now)
        _start_next(rows, now)

        return build_state(
            session,
            rows,
            changed=True,
            message=f"Accepted: '{stage_type}' marked {status}.",
        )

    return build_state(session, rows, accepted=False, message=message)


def build_state(
    session,
    rows,
    changed=False,
    accepted=True,
    message="",
):
    current = _current(rows)
    finished = can_finish(rows)

    return {
        "stages": [
            {
                "task_id": row.task_id,
                "stage": row.task.task_type,
                "title": row.task.title,
                "required": row.task.is_required,
                "status": row.status,
                "turn_count": row.turn_count,
                "min_turns": STAGE_RULES[row.task.task_type]["min_turns"],
            }
            for row in rows
        ],
        "current_stage": (
            current.task.task_type if current else None
        ),
        "can_finish": finished,
        "all_done": current is None and finished,
        "changed": changed,
        "accepted": accepted,
        "message": message,
        "instruction": (
            build_stage_instruction(session, rows, current)
            if changed
            else ""
        ),
    }


def build_stage_instruction(session, rows, current):
    lesson = session.lesson

    if current is None:
        return (
            "ALL LESSON STAGES ARE COMPLETE. In simple Uzbek, say in "
            "one or two sentences that the lesson is finished and ask "
            "the student to press the 'Yakunlash' button to see the "
            "result. Do not give scores. Do not ask any more questions."
        )

    stage = current.task.task_type
    number = rows.index(current) + 1
    total = len(rows)
    phrases = ", ".join(lesson.key_phrases or [])
    header = f"CURRENT STAGE {number} of {total}: {stage.upper()}."
    finish_hint = (
        f"As soon as this stage's goal is reached, IMMEDIATELY call "
        f"{STAGE_TOOL_NAME}(stage='{stage}', status='completed') "
        "before saying anything else. Do not keep asking questions "
        "in a finished stage."
    )

    texts = {
        "explanation": (
            f"{header} In about 15-30 seconds explain ONE key point: "
            f"{lesson.grammar_focus}. Useful phrases: {phrases}. Give one "
            "or two very short English examples (with Uzbek translation "
            "when useful). No long theory. Then ask ONE short "
            "comprehension-check question and wait. If the student is "
            "confused, explain again more simply in Uzbek. "
            f"{finish_hint}"
        ),
        "guided_practice": (
            f"{header} Give one or two short practice prompts where the "
            f"student uses: {lesson.grammar_focus}. One prompt at a time. "
            "If the student's previous answers ALREADY used this target "
            "language correctly and independently, do not practise it "
            f"again: call {STAGE_TOOL_NAME}(stage='guided_practice', "
            f"status='skipped') right away. Otherwise {finish_hint}"
        ),
        "correction": (
            f"{header} Look at the student's answers so far. If there is "
            "a REAL, important mistake, explain the most important one: "
            "say why it is wrong (in simple Uzbek if needed), give the "
            "correct version, and ask the student to say it correctly. "
            "Never invent a mistake or ask for cosmetic rephrasing. If "
            "there are no real mistakes, say so briefly and call "
            f"{STAGE_TOOL_NAME}(stage='correction', status='skipped'). "
            f"Otherwise {finish_hint}"
        ),
        "free_speaking": (
            f"{header} Ask ONE open question about: {lesson.final_task} "
            "Let the student speak independently. Do not accept only one "
            "short answer: ask natural follow-up questions so the student "
            f"applies {lesson.grammar_focus}. Do not interrupt to correct. "
            "The student must answer at least twice. "
            f"{finish_hint}"
        ),
        "final_check": (
            f"{header} This is a test of independent knowledge. Ask 3 NEW "
            "short questions or real-life situations, one at a time, that "
            f"require: {lesson.grammar_focus} ({lesson.objective}). Do NOT "
            "repeat earlier exercises. Do NOT give hints, examples or the "
            "answer. Do NOT correct the student's answers; after each "
            "answer only say a neutral 'Thank you' and ask the next "
            "question. If the student asks for help in Uzbek, only "
            "rephrase the question in Uzbek without giving the answer. "
            "The application counts the answers and will tell you when "
            "this stage is over."
        ),
    }

    return texts[stage]
