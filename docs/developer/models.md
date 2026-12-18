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

## Detailed Model Schemas

### `organizations.OrganizationRequest`

Stores public submissions requesting addition of new institutions or organizations.

| Field | Type | Attributes / Choices / Validation | Description |
|---|---|---|---|
| `id` | BigAutoField | Primary key | Unique identifier for the request record |
| `organization_name` | CharField | `max_length=200` | Full name of the requested institution/organization |
| `email_domain` | CharField | `max_length=253`, `validate_domain` | Primary email domain (e.g. `uoguelph.ca`), stored lowercase |
| `contact_email` | EmailField | | Contact email address of the submitter |
| `message` | TextField | `blank=True` | Optional additional context or notes from submitter |
| `status` | CharField | `max_length=20`, `default="new"`, choices: `new`, `approved`, `rejected` | Review status of the request |
| `created_at` | DateTimeField | `auto_now_add=True` | Timestamp when the request was submitted |

**Status Choices (`STATUS_CHOICES`):**
- `STATUS_NEW` (`"new"`): Newly submitted request awaiting review.
- `STATUS_APPROVED` (`"approved"`): Request approved by administrator.
- `STATUS_REJECTED` (`"rejected"`): Request rejected by administrator.

Planned models are described in [organizations.md](organizations.md) and in the
roadmap.
