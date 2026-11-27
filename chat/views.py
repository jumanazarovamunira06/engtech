from django.utils import timezone
from django.shortcuts import get_object_or_404
from levels.models import (
    LessonAnswerAttempt,
    LessonProgress,
    LessonTaskProgress,
)
from levels.lesson_flow import (
    can_finish,
    get_stage_rows,
    is_staged_session,
    register_student_turn,
)
import logging


logger = logging.getLogger(__name__)
from django.db.models import Prefetch


from rest_framework import generics, serializers, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from django.db import transaction

from .models import (
    DailyPractice,
    Message,
    SessionFeedback,
    SpeakingSession,
)

from .serializers import (
    SpeakingSessionSerializer,
    MessageSerializer,
    ChatRequestSerializer,
    SessionFeedbackSerializer,
    DailyPracticeDetailSerializer,
    DailyPracticeListSerializer,
)
from .services import (update_session_analytics,
                       create_session_feedback,
             )

from ai_service.services import chat_with_ai

from rest_framework.parsers import (
    MultiPartParser,
    FormParser,
    JSONParser,
)


class SpeakingSessionListCreateAPIView(
    generics.ListCreateAPIView
):
    serializer_class = SpeakingSessionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return (
            SpeakingSession.objects.filter(
                user=self.request.user
            )
            .exclude(session_type="grammar")
            .order_by("-started_at")
        )

    def perform_create(self, serializer):
        lesson = serializer.validated_data.get("lesson")

        if lesson:
            try:
                progress = LessonProgress.objects.get(
                    user=self.request.user,
                    lesson=lesson,
                )
            except LessonProgress.DoesNotExist:
                raise serializers.ValidationError(
                    {
                        "lesson": (
                            "Bu dars siz uchun hali ochilmagan."
                        )
                    }
                )

            if progress.status == "locked":
                raise serializers.ValidationError(
                    {
                        "lesson": (
                            "Avval oldingi darsni "
                            "o‘zlashtirishingiz kerak."
                        )
                    }
                ) 
                
                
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
                
                       
        
        daily_practice, created = (
            DailyPractice.objects.get_or_create(
                user=self.request.user,
                date=timezone.localdate(),
            )
        )

        serializer.save(
            user=self.request.user,
            daily_practice=daily_practice,
        )
        daily_practice.save(
            update_fields=["updated_at"]
        )

class MessageListCreateAPIView(
    generics.ListCreateAPIView
):
    serializer_class = MessageSerializer
    permission_classes = [IsAuthenticated]
    parser_classes = [
        MultiPartParser,
        FormParser,
        JSONParser,
    ]

    def get_queryset(self):
        queryset = Message.objects.filter(
            session__user=self.request.user
        )

        session_id = self.request.query_params.get("session")

        if session_id:
            queryset = queryset.filter(session_id=session_id)

        return queryset.order_by("created_at")

    def perform_create(self, serializer):
        session = serializer.validated_data["session"]

        if session.user != self.request.user:
            raise serializers.ValidationError(
                {
                    "session": (
                        "Bu session sizga tegishli emas."
                    )
                }
            )

        if session.status == "completed":
            raise serializers.ValidationError(
                {
                    "session": (
                        "Tugatilgan sessionga xabar "
                        "qo‘shib bo‘lmaydi."
                    )
                }
            )

        audio = serializer.validated_data.get("audio")
        content = serializer.validated_data.get("content")

        if not audio and not content:
            raise serializers.ValidationError(
                {
                    "detail": (
                        "Matn yoki audio fayl yuborilishi kerak."
                    )
                }
            )

        message_type = "audio" if audio else "text"

        serializer.save(
            sender="user",
            message_type=message_type,
        )


def add_session_time(session, seconds, speaking_seconds, wall_duration):
    # Vaqt qismlab keladi (har 15 s va sahifa yopilganda).
    # Jami vaqt sessiya ochiq turgan vaqtdan oshmaydi.
    try:
        seconds = max(0, int(seconds or 0))
        speaking_seconds = max(0, int(speaking_seconds or 0))
    except (TypeError, ValueError):
        return

    session.duration = min(
        session.duration + seconds,
        wall_duration,
    )
    session.speaking_duration = min(
        session.speaking_duration + speaking_seconds,
        session.duration,
    )


class SessionProgressAPIView(APIView):
    """Faol suhbat vaqtini yakunlamasdan saqlaydi. Foydalanuvchi
    "Yakunlash"siz chiqib ketsa ham vaqt yo'qolmaydi."""

    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        with transaction.atomic():
            session = get_object_or_404(
                SpeakingSession.objects.select_for_update(),
                pk=pk,
                user=request.user,
                status="active",
            )
            wall_duration = int(
                (timezone.now() - session.started_at).total_seconds()
            )

            add_session_time(
                session,
                request.data.get("duration_seconds"),
                request.data.get("speaking_seconds"),
                wall_duration,
            )
            session.save(
                update_fields=["duration", "speaking_duration"]
            )

        return Response(
            {
                "duration": session.duration,
                "speaking_duration": session.speaking_duration,
            }
        )


class FinishSpeakingSessionAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        with transaction.atomic():
            try:
                session = (
                    SpeakingSession.objects
                    .select_for_update()
                    .get(
                        pk=pk,
                        user=request.user,
                    )
                )
            except SpeakingSession.DoesNotExist:
                return Response(
                    {
                        "detail": (
                            "Session topilmadi."
                        )
                    },
                    status=status.HTTP_404_NOT_FOUND,
                )

            if (
                session.status == "completed"
                or session.ended_at is not None
            ):
                return Response(
                    {
                        "detail": (
                            "Bu session avval tugatilgan."
                        )
                    },
                    status=(
                        status.HTTP_400_BAD_REQUEST
                    ),
                )

            has_session_activity = (
                Message.objects.filter(
                    session=session,
                    sender="user",
                ).exists()
                or LessonAnswerAttempt.objects.filter(
                    session=session
                ).exists()
            )

            session.ended_at = timezone.now()

            wall_duration = max(
                0,
                int(
                    (
                        session.ended_at
                        - session.started_at
                    ).total_seconds()
                ),
            )

            reported_duration = request.data.get(
                "duration_seconds"
            )

            if not has_session_activity:
                session.duration = 0
            elif reported_duration is None:
                # Eski frontend bilan vaqtincha moslik.
                session.duration = wall_duration
            else:
                try:
                    reported_duration = int(
                        reported_duration
                    )
                except (TypeError, ValueError):
                    return Response(
                        {
                            "detail": (
                                "duration_seconds butun "
                                "son bo‘lishi kerak."
                            )
                        },
                        status=(
                            status.HTTP_400_BAD_REQUEST
                        ),
                    )

                if reported_duration < 0:
                    return Response(
                        {
                            "detail": (
                                "duration_seconds manfiy "
                                "bo‘lishi mumkin emas."
                            )
                        },
                        status=(
                            status.HTTP_400_BAD_REQUEST
                        ),
                    )

                # Frontend oxirgi saqlashdan keyingi vaqtni
                # yuboradi; u oldin saqlanganiga qo'shiladi
                add_session_time(
                    session,
                    reported_duration,
                    request.data.get("speaking_seconds"),
                    wall_duration,
                )

            session.turn_count = (
                Message.objects.filter(
                    session=session,
                    sender="user",
                )
                .exclude(content="")
                .count()
            )
            session.status = "completed"

            session.save(
                update_fields=[
                    "ended_at",
                    "duration",
                    "speaking_duration",
                    "turn_count",
                    "status",
                ]
            )

            if (
                session.lesson_id is not None
                and has_session_activity
            ):
                progress = (
                    LessonProgress.objects
                    .select_for_update()
                    .get(
                        user=request.user,
                        lesson=session.lesson,
                    )
                )

                progress.attempts_count += 1
                progress.save(
                    update_fields=[
                        "attempts_count",
                        "updated_at",
                    ]
                )

            if session.daily_practice_id:
                session.daily_practice.save(
                    update_fields=["updated_at"]
                )

            # Grammatika mashqi alohida bo'lim: umumiy natijalarga
            # (XP, statistika, baholar) qo'shilmaydi.
            is_grammar = session.session_type == "grammar"

            analytics_result = (
                {
                    "xp_earned": 0,
                    "interaction_count": 0,
                    "minutes_practiced": 0,
                }
                if is_grammar
                else update_session_analytics(session)
            )

        feedback_created = False
        feedback = None

        if has_session_activity and not is_grammar:
            try:
                feedback = create_session_feedback(
                    session
                )
                feedback_created = (
                    feedback is not None
                )
            except Exception:
                logger.exception(
                    "Session feedback creation failed."
                )

        response_data = (
            SpeakingSessionSerializer(
                session
            ).data
        )

        response_data["analytics"] = (
            analytics_result
        )
        response_data["feedback_created"] = (
            feedback_created
        )

        if session.lesson_id is not None:
            lesson_progress = (
                LessonProgress.objects.filter(
                    user=request.user,
                    lesson=session.lesson,
                )
                .values(
                    "status",
                    "best_score",
                    "attempts_count",
                    "mastered_at",
                )
                .first()
            )

            staged = is_staged_session(session)
            task_progress = LessonTaskProgress.objects.filter(
                session=session
            )

            if staged:
                task_progress = task_progress.filter(
                    task__is_active=True
                )

            task_progress = list(
                task_progress
                .select_related("task")
                .order_by("task__number")
                .values(
                    "task__number",
                    "task__title",
                    "task__task_type",
                    "task__is_required",
                    "status",
                    "turn_count",
                    "score",
                    "feedback",
                )
            )

            response_data["lesson_result"] = {
                "progress": lesson_progress,
                "tasks": task_progress,
                # Majburiy bosqichlar tugamagan bo'lsa dars
                # o'zlashtirilgan deb hisoblanmaydi
                "lesson_complete": (
                    can_finish(get_stage_rows(session))
                    if staged
                    else None
                ),
            }

        return Response(
            response_data,
            status=status.HTTP_200_OK,
        )


class RetrySessionFeedbackAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        session = get_object_or_404(
            SpeakingSession.objects.select_related(
                "lesson"
            ),
            pk=pk,
            user=request.user,
        )

        if session.status != "completed":
            return Response(
                {
                    "detail": (
                        "Faqat tugatilgan sessiya "
                        "bahosini qayta yaratish mumkin."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        existing_feedback = (
            SessionFeedback.objects.filter(
                session=session
            )
            .order_by("id")
            .first()
        )

        if existing_feedback is not None:
            return Response(
                {
                    "created": False,
                    "feedback": (
                        SessionFeedbackSerializer(
                            existing_feedback
                        ).data
                    ),
                },
                status=status.HTTP_200_OK,
            )

        try:
            feedback = create_session_feedback(
                session
            )
        except Exception:
            logger.exception(
                "Session feedback retry failed."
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

        if feedback is None:
            return Response(
                {
                    "detail": (
                        "Baholash uchun foydalanuvchi "
                        "nutqi yetarli emas."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        response_data = {
            "created": True,
            "feedback": (
                SessionFeedbackSerializer(
                    feedback
                ).data
            ),
        }

        if session.lesson_id is not None:
            response_data["task_progress"] = list(
                LessonTaskProgress.objects.filter(
                    session=session
                )
                .order_by("task__number")
                .values(
                    "task__number",
                    "task__title",
                    "status",
                    "score",
                    "feedback",
                )
            )

        return Response(
            response_data,
            status=status.HTTP_201_CREATED,
        )


class ChatAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = ChatRequestSerializer(
            data=request.data
        )

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST,
            )

        session_id = serializer.validated_data[
            "session"
        ]
        user_message = serializer.validated_data[
            "message"
        ]

        try:
            session = SpeakingSession.objects.get(
                id=session_id,
                user=request.user,
            )
        except SpeakingSession.DoesNotExist:
            return Response(
                {"detail": "Session topilmadi."},
                status=status.HTTP_404_NOT_FOUND,
            )

        if session.status == "completed":
            return Response(
                {
                    "detail": (
                        "Tugatilgan sessionda "
                        "yozish mumkin emas."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        previous_messages = list(
            Message.objects.filter(
                session=session,
            )
            .order_by("-created_at")
            .values("sender", "content")[:20]
        )
        previous_messages.reverse()

        Message.objects.create(
            session=session,
            sender="user",
            content=user_message,
            message_type="text",
        )

        profile = request.user.profile

        try:
            ai_result = chat_with_ai(
                message=user_message,
                level=profile.current_stage,
                conversation_history=previous_messages,
            )
        except Exception:
            logger.exception("Chat AI reply failed.")

            return Response(
                {
                    "detail": (
                        "AI hozir band, javob tayyorlanmadi. "
                        "Birozdan keyin qayta yozib ko‘ring."
                    )
                },
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        ai_response = ai_result["reply"]

        Message.objects.create(
            session=session,
            sender="ai",
            content=ai_response,
            message_type="text",
        )
        return Response(
            {
                "user_message": user_message,
                "ai_response": ai_response,
                "grammar_score": ai_result["grammar_score"],
                "fluency_score": ai_result["fluency_score"],
                "vocabulary_score": ai_result["vocabulary_score"],
                "pronunciation_score": ai_result["pronunciation_score"],
                "mistakes": ai_result["mistakes"],
                "suggestions": ai_result["suggestions"],
                "feedback": ai_result["feedback"],
            },
            status=status.HTTP_200_OK,
        )
                

class SessionFeedbackAPIView(generics.RetrieveAPIView):
    serializer_class = SessionFeedbackSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        session = get_object_or_404(
            SpeakingSession,
            pk=self.kwargs["pk"],
            user=self.request.user,
        )

        return get_object_or_404(
            SessionFeedback,
            session=session,
        )
        
        
class LiveTranscriptAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        session_id = request.data.get("session")
        user_transcript = request.data.get(
            "user_transcript", ""
        ).strip()
        ai_transcript = request.data.get(
            "ai_transcript", ""
        ).strip()

        try:
            session = SpeakingSession.objects.get(
                id=session_id,
                user=request.user,
                status="active",
            )
        except SpeakingSession.DoesNotExist:
            return Response(
                {
                    "detail": (
                        "Faol suhbat sessiyasi topilmadi."
                    )
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        if not user_transcript and not ai_transcript:
            return Response(
                {
                    "detail": (
                        "Saqlash uchun suhbat matni yo‘q."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        created_messages = []

        with transaction.atomic():
            if user_transcript:
                created_messages.append(
                    Message.objects.create(
                        session=session,
                        sender="user",
                        content=user_transcript,
                        message_type="text",
                    )
                )

            if ai_transcript:
                created_messages.append(
                    Message.objects.create(
                        session=session,
                        sender="ai",
                        content=ai_transcript,
                        message_type="text",
                    )
                )

        response_data = {
            "saved": True,
            "message_ids": [
                message.id
                for message in created_messages
            ],
        }

        # Darsda o'quvchi javobi joriy bosqichga yoziladi
        if (
            session.lesson_id is not None
            and user_transcript
            and is_staged_session(session)
        ):
            response_data["lesson_state"] = (
                register_student_turn(
                    session,
                    user_transcript,
                )
            )

        return Response(
            response_data,
            status=status.HTTP_201_CREATED,
        )
        
        
class DailyPracticeHistoryListAPIView(
    generics.ListAPIView
):
    serializer_class = (
        DailyPracticeListSerializer
    )
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        sessions = (
            SpeakingSession.objects
            .exclude(session_type="grammar")
            .select_related("lesson")
            .prefetch_related("feedbacks")
            .order_by("started_at")
        )

        return (
            DailyPractice.objects
            .filter(user=self.request.user)
            .prefetch_related(
                Prefetch(
                    "sessions",
                    queryset=sessions,
                )
            )
            .order_by("-date")
        )


class DailyPracticeHistoryDetailAPIView(
    generics.RetrieveAPIView
):
    serializer_class = (
        DailyPracticeDetailSerializer
    )
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        sessions = (
            SpeakingSession.objects
            .exclude(session_type="grammar")
            .select_related("lesson")
            .prefetch_related(
                "messages",
                "feedbacks",
                "lesson_answer_attempts",
            )
            .order_by("started_at")
        )

        return (
            DailyPractice.objects
            .filter(user=self.request.user)
            .prefetch_related(
                Prefetch(
                    "sessions",
                    queryset=sessions,
                )
            )
        )
