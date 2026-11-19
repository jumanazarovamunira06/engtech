import re
import logging

logger = logging.getLogger(__name__)

from django.db import transaction
from django.utils import timezone

from django.shortcuts import get_object_or_404
from django.db.models import Prefetch

from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import (
    Lesson,
    LessonTask,
    LessonTaskProgress,
    LessonProgress,
    LessonQuestion,
    PlacementAnswer,
    PlacementAssessment,
    PlacementQuestion,
    SpeakingStage,
    LessonAnswerAttempt,
    StageExamAnswer,
    StageExamAttempt,
    StageExamQuestion,
)

from .serializers import (
    LessonProgressSerializer,
    LessonSerializer,
    LessonTaskProgressSerializer,
    PlacementAnswerSerializer,
    PlacementAssessmentSerializer,
    PlacementQuestionSerializer,
    SpeakingStageSerializer,
    LessonAnswerAttemptSerializer,
    StageExamAnswerSerializer,
    StageExamAttemptSerializer,
    StageExamQuestionSerializer,
)

from .services import (
    complete_placement,
    get_or_create_placement,
    start_placement,
    record_question_result,
    complete_stage_exam,
    start_stage_exam,
    build_lesson_coach_instruction,
)
from .lesson_flow import (
    apply_stage_signal,
    is_staged_session,
    start_flow,
)

from ai_service.services import (
    evaluate_lesson_answer,
    evaluate_placement,
    evaluate_stage_exam,
)

from chat.models import (
    DailyPractice,
    SpeakingSession,
)


class PlacementStatusAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        assessment = get_or_create_placement(
            request.user
        )

        serializer = PlacementAssessmentSerializer(
            assessment
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK,
        )


class StartPlacementAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        questions = PlacementQuestion.objects.filter(
            is_active=True
        ).order_by("number")[:10]

        if len(questions) != 10:
            return Response(
                {
                    "detail": (
                        "Placement testi uchun "
                        "10 ta faol savol kerak."
                    )
                },
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        assessment = start_placement(
            request.user
        )

        return Response(
            {
                "assessment": (
                    PlacementAssessmentSerializer(
                        assessment
                    ).data
                ),
                "questions": (
                    PlacementQuestionSerializer(
                        questions,
                        many=True,
                    ).data
                ),
            },
            status=status.HTTP_200_OK,
        )


class CurrentCurriculumAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        profile = request.user.profile

        if profile.stage is None:
            return Response(
                {
                    "detail": (
                        "Avval daraja aniqlash "
                        "testini tugating."
                    )
                },
                status=status.HTTP_409_CONFLICT,
            )

        active_questions = LessonQuestion.objects.filter(
            is_active=True
        ).order_by("number")

        active_lessons = Lesson.objects.filter(
            is_active=True
        ).order_by("number").prefetch_related(
            Prefetch(
                "questions",
                queryset=active_questions,
            )
        )

        stage = SpeakingStage.objects.prefetch_related(
            Prefetch(
                "lessons",
                queryset=active_lessons,
            )
        ).get(pk=profile.stage_id)

        progress = LessonProgress.objects.filter(
            user=request.user,
            lesson__stage=stage,
        ).select_related(
            "lesson",
            "lesson__stage",
        ).order_by("lesson__number")

        return Response(
            {
                "stage": SpeakingStageSerializer(
                    stage
                ).data,
                "progress": LessonProgressSerializer(
                    progress,
                    many=True,
                ).data,
            },
            status=status.HTTP_200_OK,
        )


class LessonDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        try:
            progress = LessonProgress.objects.select_related(
                "lesson",
                "lesson__stage",
            ).get(
                user=request.user,
                lesson_id=pk,
            )
        except LessonProgress.DoesNotExist:
            return Response(
                {
                    "detail": (
                        "Bu dars siz uchun "
                        "hali ochilmagan."
                    )
                },
                status=status.HTTP_403_FORBIDDEN,
            )

        if progress.status == "locked":
            return Response(
                {
                    "detail": (
                        "Avval oldingi darsni "
                        "o‘zlashtiring."
                    )
                },
                status=status.HTTP_403_FORBIDDEN,
            )

        lesson = Lesson.objects.prefetch_related(
            Prefetch(
                "questions",
                queryset=LessonQuestion.objects.filter(
                    is_active=True
                ).order_by("number"),
            )
        ).get(pk=pk)

        return Response(
            {
                "lesson": LessonSerializer(
                    lesson
                ).data,
                "progress": LessonProgressSerializer(
                    progress
                ).data,
            },
            status=status.HTTP_200_OK,
        )


class PlacementAnswerAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            assessment = (
                request.user.placement_assessment
            )
        except PlacementAssessment.DoesNotExist:
            return Response(
                {
                    "detail": (
                        "Placement testi boshlanmagan."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        if assessment.status != "in_progress":
            return Response(
                {
                    "detail": (
                        "Placement testi faol emas."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        serializer = PlacementAnswerSerializer(
            data=request.data
        )
        serializer.is_valid(
            raise_exception=True
        )

        question = serializer.validated_data[
            "question"
        ]
        transcript = serializer.validated_data[
            "transcript"
        ].strip()
        audio = serializer.validated_data.get(
            "audio"
        )

        sentence_parts = [
            part
            for part in re.split(
                r"[.!?]+",
                transcript,
            )
            if part.strip()
        ]

        sentence_count = len(sentence_parts)

        defaults = {
            "transcript": transcript,
            "sentence_count": sentence_count,
        }

        if audio is not None:
            defaults["audio"] = audio

        answer, created = (
            PlacementAnswer.objects.update_or_create(
                assessment=assessment,
                question=question,
                defaults=defaults,
            )
        )

        output = PlacementAnswerSerializer(
            answer
        )

        return Response(
            output.data,
            status=(
                status.HTTP_201_CREATED
                if created
                else status.HTTP_200_OK
            ),
        )


class FinishPlacementAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            assessment = (
                request.user.placement_assessment
            )
        except PlacementAssessment.DoesNotExist:
            return Response(
                {
                    "detail": (
                        "Placement testi boshlanmagan."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        if assessment.status == "completed":
            return Response(
                PlacementAssessmentSerializer(
                    assessment
                ).data,
                status=status.HTTP_200_OK,
            )

        if assessment.status != "in_progress":
            return Response(
                {
                    "detail": (
                        "Placement testi faol emas."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        questions = list(
            PlacementQuestion.objects.filter(
                is_active=True
            ).order_by("number")[:10]
        )

        answers = {
            answer.question_id: answer
            for answer in assessment.answers.all()
        }

        missing_questions = [
            question.number
            for question in questions
            if question.id not in answers
        ]

        if missing_questions:
            return Response(
                {
                    "detail": (
                        "Barcha 10 ta savolga "
                        "javob berish kerak."
                    ),
                    "missing_questions": (
                        missing_questions
                    ),
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        transcript_parts = []

        for question in questions:
            answer = answers[question.id]

            transcript_parts.append(
                (
                    f"Question {question.number}: "
                    f"{question.question_text}\n"
                    f"Minimum sentences: "
                    f"{question.minimum_sentences}\n"
                    f"Evaluation guidance: "
                    f"{question.answer_guidance}\n"
                    f"Student answer: "
                    f"{answer.transcript}"
                )
            )

        transcript = "\n\n".join(
            transcript_parts
        )

        try:
            result = evaluate_placement(
                transcript=transcript
            )
        except Exception:
            logger.exception(
                "Placement AI evaluation failed."
            )

            return Response(
                {
                    "detail": (
                        "AI baholash vaqtincha ishlamadi. "
                        "Birozdan keyin yana urinib ko‘ring."
                    )
                },
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        overall_score = result[
            "overall_score"
        ]

        if overall_score < 25:
            stage_number = 1  # Beginner
        elif overall_score < 40:
            stage_number = 2  # Elementary
        elif overall_score < 55:
            stage_number = 3  # Pre-Intermediate
        elif overall_score < 70:
            stage_number = 4  # Intermediate
        elif overall_score < 85:
            stage_number = 5  # Upper-Intermediate
        else:
            stage_number = 6  # Advanced

        stage = get_object_or_404(
            SpeakingStage,
            number=stage_number,
            is_active=True,
        )

        assessment = complete_placement(
            user=request.user,
            stage=stage,
            overall_score=overall_score,
            grammar_score=result[
                "grammar_score"
            ],
            fluency_score=result[
                "fluency_score"
            ],
            vocabulary_score=result[
                "vocabulary_score"
            ],
            pronunciation_score=result[
                "pronunciation_score"
            ],
            feedback=result["feedback"],
        )

        return Response(
            PlacementAssessmentSerializer(
                assessment
            ).data,
            status=status.HTTP_200_OK,
        )


class LessonAnswerAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = LessonAnswerAttemptSerializer(
            data=request.data
        )
        serializer.is_valid(
            raise_exception=True
        )

        session = serializer.validated_data[
            "session"
        ]
        question = serializer.validated_data[
            "question"
        ]
        transcript = serializer.validated_data[
            "transcript"
        ].strip()
        audio = serializer.validated_data.get(
            "audio"
        )
        assistance_level = (
            serializer.validated_data.get(
                "assistance_level",
                "none",
            )
        )

        if session.user != request.user:
            return Response(
                {
                    "detail": (
                        "Bu sessiya sizga tegishli emas."
                    )
                },
                status=status.HTTP_403_FORBIDDEN,
            )

        if session.status != "active":
            return Response(
                {
                    "detail": (
                        "Bu speaking sessiyasi faol emas."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        if (
            session.lesson is None
            or question.lesson_id
            != session.lesson_id
        ):
            return Response(
                {
                    "detail": (
                        "Savol ushbu darsga tegishli emas."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            progress = LessonProgress.objects.get(
                user=request.user,
                lesson=session.lesson,
            )
        except LessonProgress.DoesNotExist:
            return Response(
                {
                    "detail": (
                        "Dars progressi topilmadi."
                    )
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        if progress.status == "locked":
            return Response(
                {
                    "detail": (
                        "Bu dars hali yopiq."
                    )
                },
                status=status.HTTP_403_FORBIDDEN,
            )

        sentence_parts = [
            part
            for part in re.split(
                r"[.!?]+",
                transcript,
            )
            if part.strip()
        ]

        sentence_count = max(
            1,
            len(sentence_parts),
        )

        attempt = LessonAnswerAttempt.objects.create(
            progress=progress,
            session=session,
            question=question,
            transcript=transcript,
            audio=audio,
            assistance_level=assistance_level,
            sentence_count=sentence_count,
        )

        try:
            result = evaluate_lesson_answer(
                transcript=transcript,
                question=question.question_text,
                answer_guidance=(
                    question.answer_guidance
                ),
                minimum_sentences=(
                    question.minimum_sentences
                ),
                level=(
                    progress.lesson.stage.name
                ),
            )
        except Exception as evaluation_error:
            logger.exception(
                "Lesson answer evaluation failed."
            )

            attempt.evaluation_status = "failed"
            attempt.evaluation_error = str(
                evaluation_error
            )
            attempt.save(
                update_fields=[
                    "evaluation_status",
                    "evaluation_error",
                    "updated_at",
                ]
            )

            return Response(
                {
                    "detail": (
                        "AI baholash vaqtincha ishlamadi. "
                        "Javob saqlandi va keyin qayta "
                        "baholanishi mumkin."
                    ),
                    "attempt": (
                        LessonAnswerAttemptSerializer(
                            attempt
                        ).data
                    ),
                },
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        attempt.overall_score = result[
            "overall_score"
        ]
        attempt.grammar_score = result[
            "grammar_score"
        ]
        attempt.fluency_score = result[
            "fluency_score"
        ]
        attempt.vocabulary_score = result[
            "vocabulary_score"
        ]
        attempt.pronunciation_score = result[
            "pronunciation_score"
        ]
        attempt.mistakes = result["mistakes"]
        attempt.corrected_answer = result[
            "corrected_answer"
        ]
        attempt.suggestions = result[
            "suggestions"
        ]
        attempt.feedback = result["feedback"]
        attempt.evaluation_status = "completed"
        attempt.evaluation_error = ""

        attempt.save(
            update_fields=[
                "overall_score",
                "grammar_score",
                "fluency_score",
                "vocabulary_score",
                "pronunciation_score",
                "mistakes",
                "corrected_answer",
                "suggestions",
                "feedback",
                "evaluation_status",
                "evaluation_error",
                "updated_at",
            ]
        )

        record_question_result(
            progress=progress,
            question=question,
            score=attempt.overall_score,
            assistance_level=assistance_level,
            feedback=attempt.feedback,
        )

        return Response(
            LessonAnswerAttemptSerializer(
                attempt
            ).data,
            status=status.HTTP_201_CREATED,
        )


class StageExamStatusAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        profile = request.user.profile

        if profile.stage is None:
            return Response(
                {
                    "detail": (
                        "Avval placement testini "
                        "tugating."
                    )
                },
                status=status.HTTP_409_CONFLICT,
            )

        lessons = Lesson.objects.filter(
            stage=profile.stage,
            is_active=True,
        )

        mastered_count = (
            LessonProgress.objects.filter(
                user=request.user,
                lesson__in=lessons,
                status="mastered",
            ).count()
        )

        latest_attempt = (
            StageExamAttempt.objects.filter(
                user=request.user,
                stage=profile.stage,
            )
            .select_related("stage", "session")
            .first()
        )

        return Response(
            {
                "stage": {
                    "id": profile.stage_id,
                    "name": profile.stage.name,
                },
                "total_lessons": lessons.count(),
                "mastered_lessons": mastered_count,
                "exam_available": (
                    lessons.exists()
                    and mastered_count
                    == lessons.count()
                ),
                "latest_attempt": (
                    StageExamAttemptSerializer(
                        latest_attempt
                    ).data
                    if latest_attempt
                    else None
                ),
            }
        )


class StartStageExamAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        profile = request.user.profile

        if profile.stage is None:
            return Response(
                {
                    "detail": (
                        "Avval placement testini "
                        "tugating."
                    )
                },
                status=status.HTTP_409_CONFLICT,
            )

        lessons = Lesson.objects.filter(
            stage=profile.stage,
            is_active=True,
        )

        if not lessons.exists():
            return Response(
                {
                    "detail": (
                        "Bu bosqichda faol dars yo‘q."
                    )
                },
                status=status.HTTP_409_CONFLICT,
            )

        mastered_count = (
            LessonProgress.objects.filter(
                user=request.user,
                lesson__in=lessons,
                status="mastered",
            ).count()
        )

        if mastered_count != lessons.count():
            return Response(
                {
                    "detail": (
                        "Avval bosqichdagi barcha "
                        "darslarni o‘zlashtiring."
                    )
                },
                status=status.HTTP_403_FORBIDDEN,
            )

        questions = list(
            StageExamQuestion.objects.filter(
                stage=profile.stage,
                is_active=True,
            ).order_by("number")[:10]
        )

        if len(questions) != 10:
            return Response(
                {
                    "detail": (
                        "Bosqich imtihoni uchun "
                        "10 ta faol savol kerak."
                    )
                },
                status=(
                    status.HTTP_503_SERVICE_UNAVAILABLE
                ),
            )

        attempt = start_stage_exam(
            user=request.user,
            stage=profile.stage,
        )

        return Response(
            {
                "attempt": (
                    StageExamAttemptSerializer(
                        attempt
                    ).data
                ),
                "questions": (
                    StageExamQuestionSerializer(
                        questions,
                        many=True,
                    ).data
                ),
            },
            status=status.HTTP_200_OK,
        )


class StageExamAnswerAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = StageExamAnswerSerializer(
            data=request.data
        )
        serializer.is_valid(
            raise_exception=True
        )

        attempt = serializer.validated_data[
            "attempt"
        ]
        question = serializer.validated_data[
            "question"
        ]
        transcript = serializer.validated_data[
            "transcript"
        ].strip()
        audio = serializer.validated_data.get(
            "audio"
        )

        if attempt.user != request.user:
            return Response(
                {
                    "detail": (
                        "Bu imtihon sizga tegishli emas."
                    )
                },
                status=status.HTTP_403_FORBIDDEN,
            )

        if attempt.status != "in_progress":
            return Response(
                {
                    "detail": (
                        "Bu imtihon faol emas."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        if question.stage_id != attempt.stage_id:
            return Response(
                {
                    "detail": (
                        "Savol ushbu bosqichga "
                        "tegishli emas."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        parts = [
            part
            for part in re.split(
                r"[.!?]+",
                transcript,
            )
            if part.strip()
        ]

        defaults = {
            "transcript": transcript,
            "sentence_count": max(
                1,
                len(parts),
            ),
        }

        if audio is not None:
            defaults["audio"] = audio

        answer, created = (
            StageExamAnswer.objects.update_or_create(
                attempt=attempt,
                question=question,
                defaults=defaults,
            )
        )

        return Response(
            StageExamAnswerSerializer(
                answer
            ).data,
            status=(
                status.HTTP_201_CREATED
                if created
                else status.HTTP_200_OK
            ),
        )


class FinishStageExamAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        try:
            attempt = (
                StageExamAttempt.objects
                .select_related(
                    "stage",
                    "session",
                )
                .get(
                    pk=pk,
                    user=request.user,
                )
            )
        except StageExamAttempt.DoesNotExist:
            return Response(
                {
                    "detail": (
                        "Imtihon topilmadi."
                    )
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        if attempt.status == "completed":
            return Response(
                StageExamAttemptSerializer(
                    attempt
                ).data
            )

        questions = list(
            StageExamQuestion.objects.filter(
                stage=attempt.stage,
                is_active=True,
            ).order_by("number")[:10]
        )

        answers = {
            answer.question_id: answer
            for answer in attempt.answers.all()
        }

        missing = [
            question.number
            for question in questions
            if question.id not in answers
        ]

        if missing:
            return Response(
                {
                    "detail": (
                        "Barcha 10 ta savolga "
                        "javob bering."
                    ),
                    "missing_questions": missing,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        transcript_parts = []

        for question in questions:
            answer = answers[question.id]

            transcript_parts.append(
                (
                    f"Question {question.number}: "
                    f"{question.question_text}\n"
                    f"Minimum sentences: "
                    f"{question.minimum_sentences}\n"
                    f"Evaluation guidance: "
                    f"{question.answer_guidance}\n"
                    f"Student answer: "
                    f"{answer.transcript}"
                )
            )

        transcript = "\n\n".join(
            transcript_parts
        )

        try:
            result = evaluate_stage_exam(
                transcript=transcript,
                stage_name=attempt.stage.name,
            )
        except Exception:
            logger.exception(
                "Stage exam evaluation failed."
            )

            return Response(
                {
                    "detail": (
                        "AI baholash vaqtincha "
                        "ishlamadi. Keyin yana "
                        "urinib ko‘ring."
                    )
                },
                status=(
                    status.HTTP_503_SERVICE_UNAVAILABLE
                ),
            )

        attempt = complete_stage_exam(
            attempt=attempt,
            result=result,
        )

        return Response(
            StageExamAttemptSerializer(
                attempt
            ).data,
            status=status.HTTP_200_OK,
        )


class StartLessonAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request, pk):
        lesson = get_object_or_404(
            Lesson.objects.select_related(
                "stage"
            ).prefetch_related(
                "tasks"
            ),
            pk=pk,
            is_active=True,
        )

        progress = get_object_or_404(
            LessonProgress,
            user=request.user,
            lesson=lesson,
        )

        if progress.status == "locked":
            return Response(
                {
                    "detail": (
                        "Avval oldingi darsni "
                        "o‘zlashtiring."
                    )
                },
                status=status.HTTP_403_FORBIDDEN,
            )

        tasks = lesson.tasks.filter(
            is_active=True
        ).order_by("number")

        if not tasks.exists():
            return Response(
                {
                    "detail": (
                        "Bu dars uchun hali o‘quv "
                        "topshiriqlari yaratilmagan."
                    )
                },
                status=(
                    status.HTTP_503_SERVICE_UNAVAILABLE
                ),
            )

        daily_practice, created = (
            DailyPractice.objects.get_or_create(
                user=request.user,
                date=timezone.localdate(),
            )
        )

        session = SpeakingSession.objects.filter(
            user=request.user,
            lesson=lesson,
            status="active",
        ).order_by(
            "-started_at"
        ).first()

        session_created = False

        if session is None:
            session = SpeakingSession.objects.create(
                user=request.user,
                daily_practice=daily_practice,
                lesson=lesson,
                title=lesson.title,
                session_type="practice",
            )
            session_created = True

        if progress.status == "available":
            progress.status = "in_progress"

            if progress.started_at is None:
                progress.started_at = timezone.now()

            progress.save(
                update_fields=[
                    "status",
                    "started_at",
                    "updated_at",
                ]
            )

        for task in tasks:
            LessonTaskProgress.objects.get_or_create(
                session=session,
                task=task,
            )

        task_progress = (
            LessonTaskProgress.objects.filter(
                session=session
            )
            .select_related("task")
            .order_by("task__number")
        )

        coach_instruction = (
            build_lesson_coach_instruction(
                user=request.user,
                lesson=lesson,
                session=session,
            )
        )

        lesson_state = start_flow(session)

        return Response(
            {
                "session": session.id,
                "session_created": session_created,
                "lesson_state": lesson_state,
                "lesson": LessonSerializer(
                    lesson
                ).data,
                "task_progress": (
                    LessonTaskProgressSerializer(
                        task_progress,
                        many=True,
                    ).data
                ),
                "coach_instruction": (
                    coach_instruction
                ),
            },
            status=(
                status.HTTP_201_CREATED
                if session_created
                else status.HTTP_200_OK
            ),
        )


class LessonStageAPIView(APIView):
    """AI ustoz `update_lesson_stage` tool signalini shu yerga
    yuboradi. Backend uni tekshirib qabul yoki rad etadi."""

    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        session = get_object_or_404(
            SpeakingSession.objects.select_related("lesson"),
            pk=pk,
            user=request.user,
            status="active",
            lesson__isnull=False,
        )

        if not is_staged_session(session):
            return Response(
                {"detail": "Bu dars sessiyasi bosqichli emas."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            apply_stage_signal(
                session,
                stage=str(request.data.get("stage", "")),
                status=str(request.data.get("status", "")),
            )
        )