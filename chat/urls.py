from django.urls import path

from django.conf import settings
from django.conf.urls.static import static

from .views import (
    SpeakingSessionListCreateAPIView,
    MessageListCreateAPIView,
    FinishSpeakingSessionAPIView,
    ChatAPIView,
    SessionFeedbackAPIView,
)


urlpatterns = [
    path(
        "api/sessions/",
        SpeakingSessionListCreateAPIView.as_view(),
        name="session-list-create",
    ),

    path(
        "api/messages/",
        MessageListCreateAPIView.as_view(),
        name="message-list-create",
    ),

    path(
        "api/chat/",
        ChatAPIView.as_view(),
        name="chat",
    ),

    path(
        "api/sessions/<int:pk>/finish/",
        FinishSpeakingSessionAPIView.as_view(),
        name="finish-session",
    ),
    
    path(
       "api/sessions/<int:pk>/feedback/",
       SessionFeedbackAPIView.as_view(),
       name="session-feedback",
),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )