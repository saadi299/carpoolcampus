from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("carpools/", include("carpools.urls")),
    path("matches/", include("matching.urls")),
    path("organizations/", include("organizations.urls")),
    path("timetable/", include("timetables.urls")),
    path("", include("core.urls")),
]
