import pytest
from django.core.management import call_command

from accounts.models import MemberProfile
from matching.demo import offset_point
from matching.distance import haversine_km


def test_offset_point_distance_and_direction():
    lat, lng = offset_point(43.9455, -78.8964, 10, 0)
    assert haversine_km(43.9455, -78.8964, lat, lng) == pytest.approx(10, abs=0.01)
    assert lat > 43.9455


@pytest.mark.django_db
def test_demo_members_live_near_their_campus(settings):
    settings.DEBUG = True
    call_command("seed")
    first = dict(MemberProfile.objects.values_list("pk", "home_lat"))
    call_command("seed")
    demo = MemberProfile.objects.filter(user__username__startswith="demo.student").select_related(
        "campus"
    )
    assert demo.count() == 300
    for m in demo:
        km = haversine_km(m.home_lat, m.home_lng, m.campus.lat, m.campus.lng)
        assert 1.9 <= km <= 25
        assert first[m.pk] == m.home_lat  # second run keeps locations
