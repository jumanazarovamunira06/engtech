from django.urls import path

from .views import (
    AnalysisAPIView,
    DailyAnalyticsView,
    WeeklyAnalyticsView,
    MonthlyAnalyticsView,
    DashboardAPIView,
    UsageAPIView,
)


urlpatterns = [
     path(
        "daily/",
        DailyAnalyticsView.as_view(),
        name="daily-analytics",
    ),

    path(
        "weekly/",
        WeeklyAnalyticsView.as_view(),
        name="weekly-analytics",
    ),

    path(
        "monthly/",
        MonthlyAnalyticsView.as_view(),
        name="monthly-analytics",
    ),
    
    path(
    "dashboard/",
    DashboardAPIView.as_view(),
    name="analytics-dashboard",
),

    path(
        "analysis/",
        AnalysisAPIView.as_view(),
        name="analytics-analysis",
    ),

    path(
        "usage/",
        UsageAPIView.as_view(),
        name="analytics-usage",
    ),
]