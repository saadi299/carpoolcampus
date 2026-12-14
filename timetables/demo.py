"""Realistic, fictional weekly timetables for the demo members (seed step).

Classes sit on a shared grid of 80-minute slots, the way universities schedule
lectures, so demo members on the same campus often share commute times. Slots
never overlap, so every generated timetable is valid.
"""

import random
from datetime import time
from pathlib import Path

import yaml
from django.conf import settings

from accounts.models import MemberProfile
from timetables.models import ClassBlock

SEED = 2026
# (start, end) pairs, 80 minutes each with a 10-minute gap, 08:10 to 20:00.
SLOTS = [
    (time(8, 10), time(9, 30)),
    (time(9, 40), time(11, 0)),
    (time(11, 10), time(12, 30)),
    (time(12, 40), time(14, 0)),
    (time(14, 10), time(15, 30)),
    (time(15, 40), time(17, 0)),
    (time(17, 10), time(18, 30)),
    (time(18, 40), time(20, 0)),
]


def course_styles() -> dict[str, tuple[str, list[str]]]:
    path = Path(settings.BASE_DIR) / "data" / "canadian_universities.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return {o["code"]: (o["course_code_style"], o["subjects"]) for o in data["organizations"]}


def make_course_code(style: str, subjects: list[str], rng: random.Random) -> str:
    digits = 3 if style.endswith("H1") else 4
    number = str(rng.randint(1, 4)) + "".join(str(rng.randint(0, 9)) for _ in range(digits - 1))
    return style.replace("{SUBJ}", rng.choice(subjects)).replace("{NUM}", number)


def seed_demo_timetables(stdout) -> None:
    """Give each demo member 3-5 weekday classes, unless they already have classes."""
    rng = random.Random(SEED)  # noqa: S311 - demo data, not security
    styles = course_styles()
    members = (
        MemberProfile.objects.filter(
            user__username__startswith="demo.student", campus__isnull=False
        )
        .exclude(classes__isnull=False)
        .select_related("organization", "campus")
        .order_by("pk")
    )
    blocks = []
    for member in members:
        style, subjects = styles.get(member.organization.code, ("{SUBJ} {NUM}", ["GEN"]))
        count = rng.randint(3, 5)
        chosen = rng.sample([(d, s) for d in range(5) for s in range(len(SLOTS))], count)
        for weekday, slot in sorted(chosen):
            start, end = SLOTS[slot]
            blocks.append(
                ClassBlock(
                    profile=member,
                    course_code=make_course_code(style, subjects, rng),
                    weekday=weekday,
                    start_time=start,
                    end_time=end,
                    campus=member.campus,
                )
            )
    ClassBlock.objects.bulk_create(blocks, batch_size=500)
    stdout.write(f"  {len(blocks)} demo classes created")
