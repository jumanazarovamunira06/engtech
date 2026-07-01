from django.urls import path
from .views import ProfileListCreateView, home

urlpatterns = [
    path('', home, name='home'),
    path('api/profiles/', ProfileListCreateView.as_view(), name='profile-list-create'),
]
