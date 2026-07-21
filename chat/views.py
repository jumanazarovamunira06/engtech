from django.utils import timezone
from django.shortcuts import get_object_or_404

from rest_framework import generics, serializers, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import SpeakingSession, Message,SessionFeedback
from .serializers import (
    SpeakingSessionSerializer,
    MessageSerializer,
    ChatRequestSerializer,
    SessionFeedbackSerializer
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
        return SpeakingSession.objects.filter(
            user=self.request.user
        ).order_by("-started_at")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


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
        return Message.objects.filter(
            session__user=self.request.user
        ).order_by("created_at")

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


class FinishSpeakingSessionAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        try:
            session = SpeakingSession.objects.get(
                pk=pk,
                user=request.user,
            )
        except SpeakingSession.DoesNotExist:
            return Response(
                {"detail": "Session topilmadi."},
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
                status=status.HTTP_400_BAD_REQUEST,
            )

        session.ended_at = timezone.now()

        duration_seconds = (
            session.ended_at - session.started_at
        ).total_seconds()

        session.duration = int(duration_seconds)
        session.status = "completed"

        session.save(
            update_fields=[
                "ended_at",
                "duration",
                "status",
            ]
        )

        update_session_analytics(session)
        
        create_session_feedback(session)

        serializer = SpeakingSessionSerializer(session)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK,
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

        Message.objects.create(
            session=session,
            sender="user",
            content=user_message,
            message_type="text",
        )

        profile = request.user.profile

        ai_result = chat_with_ai(
            message=user_message,
            level=profile.current_stage,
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