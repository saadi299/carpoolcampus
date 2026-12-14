from django.contrib import admin

from carpools.models import CarpoolRequest


@admin.register(CarpoolRequest)
class CarpoolRequestAdmin(admin.ModelAdmin):
    list_display = ("sender", "receiver", "status", "created_at", "responded_at")
    list_filter = ("status", "sender__organization")
    search_fields = ("sender__user__username", "receiver__user__username")
    list_select_related = (
        "sender__user",
        "sender__organization",
        "receiver__user",
        "receiver__organization",
    )
