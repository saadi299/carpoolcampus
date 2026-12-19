# Data models

The current list of models. Each feature that adds or changes a model updates
this page.

| App | Model | Purpose | Added |
|---|---|---|---|
| django.contrib.auth | User | login account | 1.1 |
| organizations | Organization | Educational institution or organization for member carpooling | 2.1 |
| organizations | EmailDomain | Email domain associated with an organization for member domain matching | 2.2 |
| organizations | Campus | Physical campus or location with coordinates and postal code validation | 2.3 |
| organizations | OrganizationRequest | Request by a user to add a new institution/organization to CarpoolCampus | 2.8 |
| accounts | MemberProfile | Member's organization, campus, role and home postal code | 3.1 |
| timetables | ClassBlock | One weekly class: course, weekday, times, campus | 4.1 |
| matching | GeocodeCache | Approximate coordinates per postal code (looked up once) | 5.1 |
| carpools | CarpoolRequest | A member asking another to carpool, with status | 6.1 |
| carpools | Carpool | A driver's carpool to one campus | 6.5 |
| carpools | CarpoolMember | A rider in a carpool | 6.5 |

## Detailed Models

### `organizations.OrganizationRequest`

Stores requests submitted by students or staff wishing to have their educational institution or workplace onboarded onto CarpoolCampus.

- **`organization_name`** (`CharField(max_length=200)`): Full name of the requested institution.
- **`email_domain`** (`CharField(max_length=253)`): Primary domain used for member email addresses (e.g. `uoguelph.ca`), validated with `validate_domain` and normalized to lower-case.
- **`contact_email`** (`EmailField`): Email address of the submitter for follow-up notifications.
- **`message`** (`TextField`, blank): Context, notes, or campus details provided by the requester.
- **`status`** (`CharField(max_length=20, choices=STATUS_CHOICES, default="new")`):
  - `new`: Awaiting review by platform administrators.
  - `approved`: Request accepted; organization record has been created.
  - `rejected`: Request rejected or institution not eligible.
- **`created_at`** (`DateTimeField(auto_now_add=True)`): Timestamp when the request was submitted.

Planned models are described in [organizations.md](organizations.md) and in the
roadmap.
