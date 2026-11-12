from django.urls import path
from .views import (ProfileListCreateView, home, RegisterView,MyProfileView,register_page, ContactCreateView,)
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('', home, name='home'),

    path('api/profiles/', ProfileListCreateView.as_view(), name='profile-list-create'),

    path('api/register/', RegisterView.as_view(), name='register'),
    
    path("api/contact/", ContactCreateView.as_view(), name="contact"),
    
    path('api/me/', MyProfileView.as_view(), name='my-profile'),


    path('api/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),

    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    path('register/', register_page, name='register-page'),
    
    path("contact/", ContactCreateView.as_view(), name="contact-legacy"),
]