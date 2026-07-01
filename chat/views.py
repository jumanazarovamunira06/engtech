from django.shortcuts import render

from rest_framework import generics
from .models import SpeakingSession ,Message
from .serializers import SpeakingSessionSerializer , MessageSerializer
# Create your views here.

class SpeakingSessionListCreateAPIView(generics.ListCreateAPIView):
    queryset = SpeakingSession.objects.all()
    serializer_class = SpeakingSessionSerializer


class MessageListCreateAPIView(generics.ListCreateAPIView):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer