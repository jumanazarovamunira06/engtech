import logging

from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from ai_service.services import practice_grammar

from .services import (
    build_grammar_coach_instruction,
    start_grammar_speaking,
)

from .models import (
    GrammarLevel,
    GrammarMessage,
    GrammarPractice,
    GrammarTopic,
)
from .serializers import (
    GrammarLevelSerializer,
    GrammarMessageSerializer,
    GrammarTopicDetailSerializer,
)

logger = logging.getLogger(__name__)

# Mavzu "o'zlashtirildi" deb belgilanadigan to'g'ri gaplar soni.
# Bundan keyin ham foydalanuvchi xohlagancha davom etadi.
TARGET_CORRECT = 5
MAX_HISTORY = 20


class GrammarCurriculumAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        counts = {
            practice.topic_id: practice.correct_count
            for practice in GrammarPractice.objects.filter(
                user=request.user
            )
        }

        levels = GrammarLevel.objects.filter(
            is_active=True
        ).order_by("number")

        return Response(
            {
                "target_correct": TARGET_CORRECT,
                "levels": GrammarLevelSerializer(
                    levels,
                    many=True,
                    context={"counts": counts},
                ).data,
            }
        )


class GrammarTopicAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        topic = get_object_or_404(
            GrammarTopic, pk=pk, is_active=True
        )
        practice = GrammarPractice.objects.filter(
            user=request.user, topic=topic
        ).first()

        messages = (
            GrammarMessage.objects.filter(practice=practice)
            if practice
            else GrammarMessage.objects.none()
        )

        return Response(
            {
                "topic": GrammarTopicDetailSerializer(topic).data,
                "target_correct": TARGET_CORRECT,
                "correct_count": (
                    practice.correct_count if practice else 0
                ),
                "messages": GrammarMessageSerializer(
                    messages, many=True
                ).data,
            }
        )

    def post(self, request, pk):
        topic = get_object_or_404(
            GrammarTopic, pk=pk, is_active=True
        )
        message = (request.data.get("message") or "").strip()

        if not message:
            return Response(
                {"detail": "Xabar bo‘sh bo‘lishi mumkin emas."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        practice, _ = GrammarPractice.objects.get_or_create(
            user=request.user, topic=topic
        )

        history = list(
            GrammarMessage.objects.filter(practice=practice)
            .order_by("-created_at")
            .values("sender", "content")[:MAX_HISTORY]
        )
        history.reverse()

        GrammarMessage.objects.create(
            practice=practice, sender="user", content=message
        )

        try:
            result = practice_grammar(
                topic_title=topic.title,
                pattern=topic.pattern,
                rule=topic.explanation,
                user_message=message,
                conversation_history=history,
            )
        except Exception:
            logger.exception("Grammar practice AI failed.")

            return Response(
                {
                    "detail": (
                        "AI hozir band. Xabaringiz saqlandi, "
                        "birozdan keyin qayta yozib ko‘ring."
                    )
                },
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        is_correct = bool(
            result["is_sentence"] and result["is_correct"]
        )

        GrammarMessage.objects.create(
            practice=practice,
            sender="ai",
            content=result["reply"],
            is_correct=(
                result["is_correct"]
                if result["is_sentence"]
                else None
            ),
        )

        if is_correct:
            practice.correct_count += 1
            practice.save(update_fields=["correct_count", "updated_at"])

        return Response(
            {
                "reply": result["reply"],
                "is_sentence": result["is_sentence"],
                "is_correct": is_correct,
                "correct_count": practice.correct_count,
                "target_correct": TARGET_CORRECT,
            }
        )


class GrammarSpeakingStartAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        topic = get_object_or_404(
            GrammarTopic,
            pk=request.data.get("topic"),
            is_active=True,
        )
        session = start_grammar_speaking(request.user, topic)

        return Response(
            {
                "session": session.id,
                "title": topic.title,
                "coach_instruction": build_grammar_coach_instruction(
                    request.user, topic
                ),
            },
            status=status.HTTP_201_CREATED,
        )
