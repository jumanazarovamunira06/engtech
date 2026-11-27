from django.urls import path

from .views import GrammarCurriculumAPIView, GrammarTopicAPIView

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
]
