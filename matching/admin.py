from django.contrib import admin

from matching.models import GeocodeCache


@admin.register(GeocodeCache)
class GeocodeCacheAdmin(admin.ModelAdmin):
    list_display = ("postal_code", "lat", "lng", "looked_up_at")
    search_fields = ("postal_code",)
