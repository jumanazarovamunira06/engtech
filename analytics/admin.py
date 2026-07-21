from django.contrib import admin
from .models import (
    DailyAnalytics,
    WeeklyAnalytics,
    MonthlyAnalytics,
)

admin.site.register(DailyAnalytics)
admin.site.register(WeeklyAnalytics)
admin.site.register(MonthlyAnalytics)

# Register your models here.
