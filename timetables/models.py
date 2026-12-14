"""Weekly class blocks: when a member needs to be on campus."""

from django.core.exceptions import ValidationError
from django.db import models

from accounts.models import MemberProfile
from organizations.models import Campus


class ClassBlock(models.Model):
    """One recurring weekly class for one member."""

    WEEKDAYS = [
        (0, "Monday"),
        (1, "Tuesday"),
        (2, "Wednesday"),
        (3, "Thursday"),
        (4, "Friday"),
        (5, "Saturday"),
        (6, "Sunday"),
    ]

    profile = models.ForeignKey(MemberProfile, on_delete=models.CASCADE, related_name="classes")
    course_code = models.CharField(max_length=20)
    weekday = models.PositiveSmallIntegerField(choices=WEEKDAYS)
    start_time = models.TimeField()
    end_time = models.TimeField()
    campus = models.ForeignKey(Campus, on_delete=models.CASCADE, related_name="classes")

    class Meta:
        ordering = ["weekday", "start_time"]

    def __str__(self) -> str:
        return (
            f"{self.course_code} {self.get_weekday_display()} "
            f"{self.start_time:%H:%M}-{self.end_time:%H:%M}"
        )

    def clean(self) -> None:
        super().clean()
        errors = {}
        if self.start_time and self.end_time and self.end_time <= self.start_time:
            errors["end_time"] = "The class must end after it starts."
        if (
            self.campus_id
            and self.profile_id
            and self.campus.organization_id != self.profile.organization_id
        ):
            errors["campus"] = "Choose a campus of your own organization."
        if errors:
            raise ValidationError(errors)
