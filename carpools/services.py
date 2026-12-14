"""What happens when a carpool request is accepted."""

from django.db import transaction
from django.utils import timezone

from accounts.models import MemberProfile
from carpools.models import Carpool, CarpoolMember, CarpoolRequest

CAN_DRIVE = {MemberProfile.ROLE_DRIVER, MemberProfile.ROLE_BOTH}


class CannotAccept(Exception):
    """The request cannot become a carpool (the message explains why)."""


def choose_driver(req: CarpoolRequest) -> tuple[MemberProfile, MemberProfile]:
    """(driver, rider) for a request: the receiver drives if they can, else the sender."""
    if req.receiver.role in CAN_DRIVE:
        return req.receiver, req.sender
    if req.sender.role in CAN_DRIVE:
        return req.sender, req.receiver
    raise CannotAccept("Neither of you can drive, so this cannot become a carpool.")


@transaction.atomic
def accept_request(req: CarpoolRequest) -> Carpool:
    """Accept the request and add the rider to the driver's carpool (created if needed)."""
    driver, rider = choose_driver(req)
    campus = driver.campus or rider.campus
    carpool, _ = Carpool.objects.get_or_create(driver=driver, campus=campus)
    CarpoolMember.objects.get_or_create(carpool=carpool, profile=rider)
    req.status = CarpoolRequest.ACCEPTED
    req.responded_at = timezone.now()
    req.save(update_fields=["status", "responded_at"])
    return carpool
