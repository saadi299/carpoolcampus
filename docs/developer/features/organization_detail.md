# Organization Detail Page

The organization detail page (`/organizations/<code>/`) provides a public, dedicated overview of a single active organization, listing all of its campuses (with physical street addresses and postal codes) as well as the email domains eligible for student and staff signups.

## What it does

- Resolves an organization via its unique string `code` (e.g., `ubc`, `utoronto`).
- Displays core organization metadata: name, province/territory, website link, and short code.
- Lists all associated campuses with their names, street addresses, and postal codes.
- Lists all approved signup email domains (e.g., `@ubc.ca`, `@alumni.ubc.ca`).
- Provides navigation back to the organizations list page.
- Safely responds with HTTP 404 if the requested organization code does not exist or if `is_active=False`.

## Files involved

- `organizations/views.py`: `organization_detail(request, code)` view function. Uses `get_object_or_404` on active organizations and prefetches ordered campuses and email domains in minimal SQL queries.
- `organizations/urls.py`: URL route `<str:code>/` named `detail` under the `organizations` namespace.
- `organizations/templates/organizations/organization_detail.html`: Tailwind-styled template displaying organization details, campus cards, and domain badges.
- `organizations/templates/organizations/organization_list.html`: Organization cards updated to link to `organizations:detail`.
- `organizations/tests/test_views.py`: Unit and integration tests verifying rendering, campus address/postal code display, domain lists, and 404 responses for inactive or nonexistent codes.

## Models and Queries

The view queries `organizations.models.Organization` filtered by `is_active=True`, prefetching related `campuses` (ordered by `name`) and `email_domains` (ordered by `domain`):

```python
organization = get_object_or_404(
    Organization.objects.filter(is_active=True).prefetch_related(
        Prefetch("campuses", queryset=Campus.objects.order_by("name")),
        Prefetch("email_domains", queryset=EmailDomain.objects.order_by("domain")),
    ),
    code=code,
)
```

## Design decisions

1. **Active-only constraint**: Inactive organizations must not expose campus locations or signup domains publicly; attempting to view an inactive organization triggers an immediate 404.
2. **Prefetched relations**: Campuses and email domains are fetched with `prefetch_related` using explicit `Prefetch` querysets ordered cleanly, preventing N+1 query overhead.
3. **Graceful campus fallbacks**: When a campus record has partial address information or no postal code, the UI adapts cleanly without broken layouts or formatting errors.

## Tests

Tests in `organizations/tests/test_views.py` cover:
- Successful retrieval and rendering of active organization details (HTTP 200).
- Presence of campus street addresses, postal codes, and email domains in the rendered output.
- HTTP 404 returned when querying an unknown organization code.
- HTTP 404 returned when querying an inactive organization (`is_active=False`).
- List page includes direct links pointing to `organizations:detail`.
