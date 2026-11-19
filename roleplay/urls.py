from django.urls import path

from .views import (
    RolePlayScenarioListAPIView,
    StartRolePlayAPIView,
)


urlpatterns = [
    path(
        "api/scenarios/",
        RolePlayScenarioListAPIView.as_view(),
        name="roleplay-scenario-list",
    ),

    path(
        "api/start/",
        StartRolePlayAPIView.as_view(),
        name="roleplay-start",
    ),
]
