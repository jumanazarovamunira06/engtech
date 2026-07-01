from rest_framework import serializers
from .models import SpeakingSession, Message


class SpeakingSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = SpeakingSession
        fields = "__all__"


class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = "__all__"