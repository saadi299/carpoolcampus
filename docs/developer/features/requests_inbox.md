# Requests inbox

Roadmap: 6.3

## What it does
`/carpools/requests/` (`carpools:inbox`) has two tabs: **Received** (default) and
**Sent** (`?tab=sent`), showing the other member's first name, message, status and
date. The header link **Requests** shows a badge with the number of pending
received requests, from the context processor
`carpools.context_processors.pending_requests`.

## Privacy
Received = `receiver=request.member`, sent = `sender=request.member`; nothing else
is ever listed (tested).

## Tests
`carpools/tests/test_inbox.py`.
