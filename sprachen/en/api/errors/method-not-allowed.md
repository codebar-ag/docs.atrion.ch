---
description: "Error method-not-allowed of the atrion REST API, HTTP 405: the cause, what you can do and what the answer looks like."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Method not allowed

The path exists, but not with this HTTP method.

HTTP status **405**, `type` ends in `method-not-allowed`.

## Cause

- For example `DELETE` on a mandate: atrion archives with `POST /mandates/{id}/archive` instead of deleting.

## What you can do

- The header `Allow` and `detail` name the allowed methods.

## Example

```json
{
  "type": "https://docs.atrion.ch/api/errors/method-not-allowed",
  "title": "…",
  "status": 405,
  "detail": "…",
  "instance": "…"
}
```

All error types: [Errors](index.md).
