from django.urls import path
from .views import SpeakingSessionListCreateAPIView , MessageListCreateAPIView

urlpatterns = [
    path(
        "api/sessions/",
        SpeakingSessionListCreateAPIView.as_view(),
        name="speaking-session-list-create",    
    ),
    path(
        "api/messages/",
        MessageListCreateAPIView.as_view(),
        name="message-list-create",
    ),
]