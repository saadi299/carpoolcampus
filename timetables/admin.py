from django.contrib import admin

from timetables.models import ClassBlock


@admin.register(ClassBlock)
class ClassBlockAdmin(admin.ModelAdmin):
    list_display = ("course_code", "profile", "weekday", "start_time", "end_time", "campus")
    list_filter = ("weekday", "campus__organization")
    search_fields = ("course_code", "profile__user__username")
    list_select_related = ("profile__user", "campus")
