from rest_framework import serializers
from .models import SpeakingSession, Message, SessionFeedback


class SpeakingSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = SpeakingSession
        fields = "__all__"
        read_only_fields=('user', 'started_at', 'ended_at', 'duration', )



class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = "__all__"
        read_only_fields = ("sender",
                            "message_type",
                            "is_corrected",
                            "created_at",)
        
        
class ChatRequestSerializer(serializers.Serializer):
    session = serializers.IntegerField()
    message = serializers.CharField()
    audio = serializers.FileField(required=False)
    
    
    
class SessionFeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = SessionFeedback
        fields = "__all__"