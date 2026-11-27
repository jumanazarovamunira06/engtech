from .providers import get_provider


def chat_with_ai(
    message,
    level,
    conversation_history=None,
):
    provider = get_provider()

    return provider.chat(
        message=message,
        level=level,
        conversation_history=conversation_history,
    )


def practice_grammar(
    topic_title,
    pattern,
    rule,
    user_message,
    conversation_history=None,
):
    provider = get_provider()

    return provider.practice_grammar(
        topic_title=topic_title,
        pattern=pattern,
        rule=rule,
        user_message=user_message,
        conversation_history=conversation_history,
    )


def evaluate_speaking_session(transcript, level):
    provider = get_provider()

    return provider.evaluate_session(
        transcript=transcript,
        level=level,
    )


def evaluate_placement(transcript):
    provider = get_provider()

    return provider.evaluate_placement(
        transcript=transcript,
    )


def evaluate_stage_exam(transcript, stage_name):
    provider = get_provider()

    return provider.evaluate_stage_exam(
        transcript=transcript,
        stage_name=stage_name,
    )


def evaluate_lesson_answer(
    transcript,
    question,
    answer_guidance,
    minimum_sentences,
    level,
):
    provider = get_provider()

    return provider.evaluate_lesson_answer(
        transcript=transcript,
        question=question,
        answer_guidance=answer_guidance,
        minimum_sentences=minimum_sentences,
        level=level,
    )


def evaluate_staged_lesson(**kwargs):
    return get_provider().evaluate_staged_lesson(**kwargs)


def evaluate_teacher_lesson(
    transcript,
    level,
    lesson_title,
    objective,
    tasks,
    audio_files=None,
):
    provider = get_provider()

    return provider.evaluate_teacher_lesson(
        transcript=transcript,
        level=level,
        lesson_title=lesson_title,
        objective=objective,
        tasks=tasks,
        audio_files=audio_files,
    )