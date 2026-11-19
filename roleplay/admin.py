from django.contrib import admin

from .models import RolePlayScenario, RolePlaySession


@admin.register(RolePlayScenario)
class RolePlayScenarioAdmin(admin.ModelAdmin):
    list_display = ("title", "is_active", "created_at")
    list_filter = ("is_active",)
    search_fields = ("title", "description")


admin.site.register(RolePlaySession)
