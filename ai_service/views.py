import datetime

from django.conf import settings
from google import genai
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from django.shortcuts import get_object_or_404

from chat.models import SpeakingSession
from levels.services import (
    build_lesson_coach_instruction,
)


class GeminiLiveTokenAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        session_id = request.data.get("session")

        coach_instruction = ""

        if session_id:
            session = get_object_or_404(
                SpeakingSession.objects.select_related(
                    "lesson",
                    "lesson__stage",
                    "user",
                ),
                pk=session_id,
                user=request.user,
                status="active",
            )

            if session.lesson is not None:
                coach_instruction = (
                    build_lesson_coach_instruction(
                        user=request.user,
                        lesson=session.lesson,
                        session=session,
                    )
                )
        now = datetime.datetime.now(
            tz=datetime.timezone.utc
        )

        client = genai.Client(
            api_key=settings.GEMINI_API_KEY,
            http_options={
                "api_version": "v1alpha",
            },
        )

        token = client.auth_tokens.create(
            config={
                "uses": 1,
                "expire_time": (
                    now + datetime.timedelta(minutes=30)
                ),
                "new_session_expire_time": (
                    now + datetime.timedelta(minutes=1)
                ),
                "http_options": {
                    "api_version": "v1alpha",
                },
            }
        )

        return Response({
            "token": token.name,
            "model": "gemini-3.1-flash-live-preview",
            "session": (
                session_id if session_id else None
            ),
            "coach_instruction": coach_instruction,
        })