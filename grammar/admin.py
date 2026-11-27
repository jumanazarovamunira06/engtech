from django.contrib import admin

from .models import (
    GrammarLevel,
    GrammarMessage,
    GrammarPractice,
    GrammarTopic,
)


@admin.register(GrammarLevel)
class GrammarLevelAdmin(admin.ModelAdmin):
    list_display = ("number", "name", "is_active")
    ordering = ("number",)


@admin.register(GrammarTopic)
class GrammarTopicAdmin(admin.ModelAdmin):
    list_display = ("level", "number", "title", "is_active")
    list_filter = ("level", "is_active")
    ordering = ("level", "number")


@admin.register(GrammarPractice)
class GrammarPracticeAdmin(admin.ModelAdmin):
    list_display = ("user", "topic", "correct_count", "updated_at")
    list_filter = ("topic__level",)


admin.site.register(GrammarMessage)
