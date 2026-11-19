from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import RolePlayScenario
from .serializers import (
    RolePlayScenarioSerializer,
    StartRolePlaySerializer,
)
from .services import (
    build_roleplay_instruction,
    start_roleplay,
)


class RolePlayScenarioListAPIView(
    generics.ListAPIView
):
    serializer_class = RolePlayScenarioSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return RolePlayScenario.objects.filter(
            is_active=True
        )


class StartRolePlayAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = StartRolePlaySerializer(
            data=request.data
        )
        serializer.is_valid(raise_exception=True)

        roleplay = start_roleplay(
            user=request.user,
            scenario=serializer.validated_data.get(
                "scenario"
            ),
            situation=serializer.validated_data.get(
                "situation", ""
            ),
        )

        return Response(
            {
                "session": roleplay.session_id,
                "title": roleplay.session.title,
                "coach_instruction": (
                    build_roleplay_instruction(
                        user=request.user,
                        roleplay=roleplay,
                    )
                ),
            },
            status=status.HTTP_201_CREATED,
        )
