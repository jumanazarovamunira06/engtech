import datetime

from django.conf import settings
from google import genai
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView


class GeminiLiveTokenAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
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
        })