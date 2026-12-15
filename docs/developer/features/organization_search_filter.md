# Organization Search and Province Filter

## Overview

The supported organizations list (`/organizations/`) allows prospective and existing students to browse, search, and filter Canadian institutions that participate in CarpoolCampus.

Users can perform case-insensitive text search across organization names and unique code identifiers, as well as filter by Canadian province or territory using a dropdown.

## Requirements and Behavior

1. **Text Search (`q`)**:
   - Matches against `Organization.name` or `Organization.code` using case-insensitive substring matching (`icontains`).
   - Query string whitespace is trimmed.
   - Blank queries are ignored.

2. **Province Filter (`province`)**:
   - Matches against `Organization.province` exact code (e.g., `ON`, `BC`, `QC`).
   - Sourced from `Province.choices` defined in `organizations.models.Province`.
   - When set to empty ("All provinces"), no province filtering is applied.

3. **Combined Filtering**:
   - When both parameters are provided, both constraints are applied in conjunction (`AND`).
   - Only active organizations (`is_active=True`) are queried and returned.

4. **Preserved Form State**:
   - Submitted search query `q` is preserved in the search input field (`value="{{ query }}"`).
   - Selected province is marked with `selected` in the `<select>` dropdown.
   - When any filter is active, a "Reset" link is displayed to clear query parameters.

5. **Empty Results State**:
   - When no organizations match the active criteria, an empty state banner displays `"No organizations match your search."` with a link to reset filters.

## Key Files

- `organizations/views.py`: `organization_list` view handles GET query parameters `q` and `province`, constructs filtered QuerySet, and passes choices and current parameters into template context.
- `organizations/templates/organizations/organization_list.html`: Search and filter form with Tailwind CSS, retaining query state, rendering results grid or empty state message.
- `organizations/tests/test_views.py`: Pytest suite verifying case-insensitive name and code searches, province filtering, combined query execution, form value retention, and empty state rendering.

## Query Construction and Performance

In `organizations/views.py`:

```python
def organization_list(request: HttpRequest) -> HttpResponse:
    """List active organizations with optional text search and province filter."""
    query = request.GET.get("q", "").strip()
    province = request.GET.get("province", "").strip()

    organizations = active_organizations()

    if query:
        organizations = organizations.filter(Q(name__icontains=query) | Q(code__icontains=query))

    if province:
        organizations = organizations.filter(province=province)

    context = {
        "organizations": organizations,
        "query": query,
        "selected_province": province,
        "provinces": Province.choices,
    }
    return render(
        request,
        "organizations/organization_list.html",
        context,
    )
```

The base queryset from `active_organizations()` annotates campus counts and prefetches email domains, ensuring query count remains small and constant regardless of the number of organizations displayed.

## Testing

Unit and integration tests are in `organizations/tests/test_views.py`:

- `test_search_by_name_case_insensitive`: Verifies substring match on organization name.
- `test_search_by_code_case_insensitive`: Verifies match against organization short code.
- `test_filter_by_province`: Verifies filtering by 2-letter province code.
- `test_search_and_filter_combined`: Verifies conjunction when both parameters are present.
- `test_empty_results_shows_empty_message`: Verifies empty state when no records match.
- `test_search_form_retains_submitted_values`: Verifies form input value and selected option retention.
