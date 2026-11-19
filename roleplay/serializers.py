from rest_framework import serializers

from .models import RolePlayScenario


class RolePlayScenarioSerializer(
    serializers.ModelSerializer
):
    class Meta:
        model = RolePlayScenario
        fields = (
            "id",
            "title",
            "description",
        )


class StartRolePlaySerializer(
    serializers.Serializer
):
    scenario = serializers.PrimaryKeyRelatedField(
        queryset=RolePlayScenario.objects.filter(
            is_active=True
        ),
        required=False,
    )
    situation = serializers.CharField(
        max_length=500,
        required=False,
    )

    def validate(self, attrs):
        if (
            "scenario" not in attrs
            and "situation" not in attrs
        ):
            raise serializers.ValidationError(
                "Ssenariy tanlang yoki vaziyatni "
                "o‘zingiz yozing."
            )

        return attrs
