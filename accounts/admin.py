from django.contrib import admin

from accounts.models import MemberProfile


@admin.register(MemberProfile)
class MemberProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "organization", "campus", "role", "is_verified", "created_at")
    list_filter = ("organization", "role", "is_verified")
    search_fields = ("user__username", "user__email")
    list_select_related = ("user", "organization", "campus")
    autocomplete_fields = ()
