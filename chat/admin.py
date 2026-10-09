from django.contrib import admin

from .models import (
    DailyPractice,
    Message,
    SessionFeedback,
    SpeakingSession,
)


admin.site.register(DailyPractice)
admin.site.register(SpeakingSession)
admin.site.register(Message)
admin.site.register(SessionFeedback)