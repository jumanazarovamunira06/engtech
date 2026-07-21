from rest_framework import serializers
from .models import (
    DailyAnalytics,
    WeeklyAnalytics,
    MonthlyAnalytics,
)


class DailyAnalyticsSerializer(serializers.ModelSerializer):
    class Meta:
        model = DailyAnalytics
        fields = "__all__"


class WeeklyAnalyticsSerializer(serializers.ModelSerializer):
    class Meta:
        model = WeeklyAnalytics
        fields = "__all__"


class MonthlyAnalyticsSerializer(serializers.ModelSerializer):
    class Meta:
        model = MonthlyAnalytics
        fields = "__all__"