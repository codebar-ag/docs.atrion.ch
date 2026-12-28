---
description: "Error idempotency-conflict of the atrion REST API, HTTP 409: the cause, what you can do and what the answer looks like."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Idempotency-Key already used

The same `Idempotency-Key` already came with another input.

HTTP status **409**, `type` ends in `idempotency-conflict`.

## Cause

- A key belongs to exactly one request for 24 hours. Here the operation or the input differs.

## What you can do

- For a new request, generate a new key, for example a UUID.
- For a repeated request, send exactly the same input: then the stored answer comes back.

## Example

```json
{
  "type": "https://docs.atrion.ch/api/errors/idempotency-conflict",
  "title": "…",
  "status": 409,
  "detail": "…",
  "instance": "…"
}
```

All error types: [Errors](index.md).
