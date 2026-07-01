from django.shortcuts import render

from rest_framework import generics

from .models import Profile
from .serializers import ProfileSerializer


def home(request):
    return render(request, 'users/home.html')

# Create your views here.

class ProfileListCreateView(generics.ListCreateAPIView):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer

