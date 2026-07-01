from django.contrib import admin
from .models import SpeakingSession, Message, SessionFeedback

admin.site.register(SpeakingSession)
admin.site.register(Message)
admin.site.register(SessionFeedback)
# Register your models here.
