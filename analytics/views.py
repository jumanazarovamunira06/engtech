from datetime import timedelta

from django.utils import timezone
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from levels.models import LessonProgress
from users.models import Profile

from .models import (
    DailyAnalytics,
    MonthlyAnalytics,
    WeeklyAnalytics,
)
from .serializers import (
    DailyAnalyticsSerializer,
    MonthlyAnalyticsSerializer,
    WeeklyAnalyticsSerializer,
)
from .services import (
    PERIODS,
    build_analysis,
    build_usage,
    get_practice_totals,
)


class DailyAnalyticsView(
    generics.RetrieveAPIView
):
    serializer_class = DailyAnalyticsSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        today = timezone.localdate()

        analytics = DailyAnalytics.objects.filter(
            user=self.request.user,
            date=today,
        ).first()

        if analytics is None:
            analytics = DailyAnalytics(
                user=self.request.user,
                date=today,
            )

        return analytics


class WeeklyAnalyticsView(
    generics.RetrieveAPIView
):
    serializer_class = WeeklyAnalyticsSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        today = timezone.localdate()
        week_start = today - timedelta(
            days=today.weekday()
        )
        week_end = week_start + timedelta(days=6)

        analytics = WeeklyAnalytics.objects.filter(
            user=self.request.user,
            week_start=week_start,
            week_end=week_end,
        ).first()

        if analytics is None:
            analytics = WeeklyAnalytics(
                user=self.request.user,
                week_start=week_start,
                week_end=week_end,
            )

        return analytics


class MonthlyAnalyticsView(
    generics.RetrieveAPIView
):
    serializer_class = MonthlyAnalyticsSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        today = timezone.localdate()

        analytics = MonthlyAnalytics.objects.filter(
            user=self.request.user,
            year=today.year,
            month=today.month,
        ).first()

        if analytics is None:
            analytics = MonthlyAnalytics(
                user=self.request.user,
                year=today.year,
                month=today.month,
            )

        return analytics


class DashboardAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        today = timezone.localdate()
        week_start = today - timedelta(
            days=today.weekday()
        )
        week_end = week_start + timedelta(days=6)

        profile, created = (
            Profile.objects.get_or_create(
                user=request.user
            )
        )

        daily = DailyAnalytics.objects.filter(
            user=request.user,
            date=today,
        ).first()

        if daily is None:
            daily = DailyAnalytics(
                user=request.user,
                date=today,
            )

        weekly = WeeklyAnalytics.objects.filter(
            user=request.user,
            week_start=week_start,
            week_end=week_end,
        ).first()

        if weekly is None:
            weekly = WeeklyAnalytics(
                user=request.user,
                week_start=week_start,
                week_end=week_end,
            )

        monthly = MonthlyAnalytics.objects.filter(
            user=request.user,
            month=today.month,
            year=today.year,
        ).first()

        if monthly is None:
            monthly = MonthlyAnalytics(
                user=request.user,
                month=today.month,
                year=today.year,
            )

        start_date = today - timedelta(days=6)

        daily_rows = {
            row.date: row
            for row in DailyAnalytics.objects.filter(
                user=request.user,
                date__range=[start_date, today],
            )
        }

        last_7_days = []

        for day_offset in range(7):
            current_date = (
                start_date
                + timedelta(days=day_offset)
            )
            row = daily_rows.get(current_date)

            last_7_days.append(
                {
                    "date": current_date,
                    "sessions": (
                        row.total_sessions
                        if row else 0
                    ),
                    "messages": (
                        row.total_messages
                        if row else 0
                    ),
                    "minutes": (
                        row.minutes_practiced
                        if row else 0
                    ),
                    "xp": (
                        row.xp_earned
                        if row else 0
                    ),
                }
            )

        stage_name = (
            profile.stage.name
            if profile.stage is not None
            else profile.current_stage
        )

        # Daqiqalar sessiya soniyalaridan qayta hisoblanadi
        # (qisqa sessiyalar 0 bo'lib qolmasligi uchun)
        daily_data = DailyAnalyticsSerializer(daily).data
        weekly_data = WeeklyAnalyticsSerializer(weekly).data
        monthly_data = MonthlyAnalyticsSerializer(monthly).data

        for data, start in (
            (daily_data, today),
            (weekly_data, week_start),
            (monthly_data, today.replace(day=1)),
        ):
            totals = get_practice_totals(request.user, start, today)
            data["minutes_practiced"] = totals["minutes"]
            data["total_sessions"] = totals["sessions"]

        for item in last_7_days:
            item["minutes"] = get_practice_totals(
                request.user, item["date"], item["date"]
            )["minutes"]

        lessons = LessonProgress.objects.filter(
            user=request.user,
            lesson__stage=profile.stage,
            lesson__is_active=True,
        )

        return Response(
            {
                "profile": {
                    "username": (
                        request.user.username
                    ),
                    "xp": profile.xp,
                    "current_stage": stage_name,
                    "stage_id": profile.stage_id,
                    "streak": profile.streak,
                    "daily_goal_minutes": (
                        profile.daily_goal_minutes
                    ),
                    "lessons_total": lessons.count(),
                    "lessons_mastered": lessons.filter(
                        status="mastered"
                    ).count(),
                },
                "daily": daily_data,
                "weekly": weekly_data,
                "monthly": monthly_data,
                "last_7_days": last_7_days,
            }
        )
        
        

class AnalysisAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        period = request.query_params.get("period")

        if period is None:
            return Response(
                {
                    period: build_analysis(
                        request.user,
                        period,
                    )
                    for period in PERIODS
                }
            )

        if period not in PERIODS:
            return Response(
                {
                    "detail": (
                        "period daily, weekly yoki "
                        "monthly bo‘lishi kerak."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            build_analysis(request.user, period)
        )


class UsageAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        period = request.query_params.get("period", "weekly")

        if period not in ("weekly", "monthly"):
            return Response(
                {"detail": "period weekly yoki monthly bo‘lishi kerak."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(build_usage(request.user, period))
