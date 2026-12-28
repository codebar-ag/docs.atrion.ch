---
description: "Error bad-request of the atrion REST API, HTTP 400: the cause, what you can do and what the answer looks like."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Bad request

The body of the request is not valid JSON.

HTTP status **400**, `type` ends in `bad-request`.

## Cause

- The body cannot be read as JSON, for example because of a missing quotation mark or a trailing comma.

## What you can do

- Check the body with a JSON validator. `detail` names the position.
- Do not send the request again unchanged: it fails again.

## Example

```json
{
  "type": "https://docs.atrion.ch/api/errors/bad-request",
  "title": "…",
  "status": 400,
  "detail": "…",
  "instance": "…"
}
```

All error types: [Errors](index.md).
