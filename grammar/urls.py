from django.urls import path

from .views import (
    GrammarCurriculumAPIView,
    GrammarSpeakingStartAPIView,
    GrammarTopicAPIView,
)

urlpatterns = [
    path(
        "api/curriculum/",
        GrammarCurriculumAPIView.as_view(),
        name="grammar-curriculum",
    ),
    path(
        "api/topics/<int:pk>/",
        GrammarTopicAPIView.as_view(),
        name="grammar-topic",
    ),
    path(
        "api/speaking/start/",
        GrammarSpeakingStartAPIView.as_view(),
        name="grammar-speaking-start",
    ),
]
