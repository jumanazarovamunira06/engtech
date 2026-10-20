from django.shortcuts import render, get_object_or_404,redirect
from django.contrib import messages
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User
from .serializers import RegisterSerializer
from rest_framework.generics import RetrieveAPIView


from .models import Profile
from .serializers import ProfileSerializer


def home(request):
    return render(request, 'users/home.html')
def register_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')

        data = {
            'username': username,
            'email': email,
            'password': password,
            'password2': password2,
            'first_name': first_name,
            'last_name': last_name,
        }

        serializer = RegisterSerializer(data=data)

        if serializer.is_valid():
            serializer.save()
            messages.success(request, "Ro‘yxatdan muvaffaqiyatli o‘tdingiz.")
            return redirect('login-page')

        return render(
            request,
            'users/register.html',
            {'errors': serializer.errors}
        )

    return render(request, 'users/register.html')
# Create your views here.

class ProfileListCreateView(generics.ListCreateAPIView):
    serializer_class = ProfileSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Profile.objects.filter(user=self.request.user)


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    
class MyProfileView(RetrieveAPIView):
    serializer_class = ProfileSerializer
    permission_classes = [IsAuthenticated]
    
    def get_object(self):
        return get_object_or_404(Profile, user=self.request.user)
    
from rest_framework import generics, permissions
from .serializers import ContactSerializer


class ContactCreateView(generics.CreateAPIView):
    serializer_class = ContactSerializer
    permission_classes = [permissions.AllowAny]