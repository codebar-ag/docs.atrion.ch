---
description: "Error possible-duplicate of the atrion REST API, HTTP 409: the cause, what you can do and what the answer looks like."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Possible duplicate

There is already a contact or a party that could be the same one.

HTTP status **409**, `type` ends in `possible-duplicate`.

## Cause

- Name and town, date of birth or UID match an existing entry. `candidates` names the ids you may see.

## What you can do

- If it is the same entry, use its id instead of creating a new one.
- If it really is another one, send the request with `allow_duplicate: true`. The audit records it.
- In the form, atrion warns at the same point; there you save anyway.

## Example

```json
{
  "type": "https://docs.atrion.ch/api/errors/possible-duplicate",
  "title": "…",
  "status": 409,
  "detail": "…",
  "instance": "…",
  "candidates": ["3f2c6a1e-8b4d-4c5e-9a7f-1d2e3b4c5a6f"]
}
```

All error types: [Errors](index.md).
