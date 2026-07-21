from datetime import timedelta

from django.utils import timezone
from rest_framework.views import APIView
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from users.models import Profile

from .models import (
    DailyAnalytics,
    WeeklyAnalytics,
    MonthlyAnalytics,
)

from .serializers import (
    DailyAnalyticsSerializer,
    WeeklyAnalyticsSerializer,
    MonthlyAnalyticsSerializer,
)


class DailyAnalyticsView(generics.RetrieveAPIView):
    serializer_class = DailyAnalyticsSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        analytics, created = DailyAnalytics.objects.get_or_create(
            user=self.request.user
        )

        return analytics


class WeeklyAnalyticsView(generics.RetrieveAPIView):
    serializer_class = WeeklyAnalyticsSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        today = timezone.now().date()

        week_start = today - timedelta(days=today.weekday())
        week_end = week_start + timedelta(days=6)

        analytics, created = WeeklyAnalytics.objects.get_or_create(
            user=self.request.user,
            week_start=week_start,
            week_end=week_end,
        )

        return analytics


class MonthlyAnalyticsView(generics.RetrieveAPIView):
    serializer_class = MonthlyAnalyticsSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        today = timezone.now().date()

        analytics, created = MonthlyAnalytics.objects.get_or_create(
            user=self.request.user,
            year=today.year,
            month=today.month,
        )

        return analytics
    
    
    
class DashboardAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        today = timezone.now().date()

        week_start = today - timedelta(
            days=today.weekday()
        )
        week_end = week_start + timedelta(days=6)

        profile, created = Profile.objects.get_or_create(
            user=request.user
        )

        daily, created = DailyAnalytics.objects.get_or_create(
            user=request.user,
            date=today,
        )

        weekly, created = WeeklyAnalytics.objects.get_or_create(
            user=request.user,
            week_start=week_start,
            week_end=week_end,
        )

        monthly, created = MonthlyAnalytics.objects.get_or_create(
            user=request.user,
            month=today.month,
            year=today.year,
        )

        return Response({
            "profile": {
                "username": request.user.username,
                "xp": profile.xp,
                "current_stage": profile.current_stage,
                "streak": profile.streak,
                "daily_goal_minutes": profile.daily_goal_minutes,
            },

            "daily": DailyAnalyticsSerializer(
                daily
            ).data,

            "weekly": WeeklyAnalyticsSerializer(
                weekly
            ).data,

            "monthly": MonthlyAnalyticsSerializer(
                monthly
            ).data,
        })

# Create your views here.
