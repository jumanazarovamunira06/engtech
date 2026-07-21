from django.urls import path

from .views import GeminiLiveTokenAPIView


urlpatterns = [
    path(
        "live-token/",
        GeminiLiveTokenAPIView.as_view(),
        name="gemini-live-token",
    ),
]