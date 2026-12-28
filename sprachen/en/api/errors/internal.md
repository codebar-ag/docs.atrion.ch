---
description: "Error internal of the atrion REST API, HTTP 500: the cause, what you can do and what the answer looks like."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Internal error

Something unexpected happened in atrion.

HTTP status **500**, `type` ends in `internal`.

## Cause

- The error is not caused by your input. For security reasons the answer gives no detail.

## What you can do

- Repeat the request with the same `Idempotency-Key`: that way nothing is created twice.
- If the error remains, report it with the value of `instance`. It leads to the entry in the audit and in the server log.

## Example

```json
{
  "type": "https://docs.atrion.ch/api/errors/internal",
  "title": "…",
  "status": 500,
  "detail": "…",
  "instance": "…"
}
```

All error types: [Errors](index.md).
