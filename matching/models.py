from django.db import models


class GeocodeCache(models.Model):
    """Approximate coordinates for a postal code, so each code is looked up only once."""

    postal_code = models.CharField(max_length=7, unique=True)
    lat = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    lng = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    looked_up_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Geocode cache entry"
        verbose_name_plural = "Geocode cache"

    def __str__(self) -> str:
        return self.postal_code
