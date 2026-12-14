# Log in and log out

Roadmap: 3.3

## What it does
- `/accounts/login/` (`accounts:login`): Django `LoginView` with `EmailLoginForm`,
  which labels the field "Email" and lower-cases it (usernames are lower-case emails).
  Logged-in visitors are redirected away.
- `/accounts/logout/` (`accounts:logout`): Django `LogoutView`, POST only (a small
  form in the header), then redirect to the home page.
- `LOGIN_URL` is the named route `accounts:login`.

## Files
`accounts/forms.py`, `accounts/urls.py`, `accounts/templates/registration/login.html`,
`templates/base.html`, `config/settings.py`.

## Tests
`accounts/tests/test_login.py`: email in any case, wrong password, POST-only
logout, header links.
