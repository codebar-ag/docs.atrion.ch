---
description: "Error rate-limited of the atrion REST API, HTTP 429: the cause, what you can do and what the answer looks like."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Too many requests

A limit for requests within a period has been reached.

HTTP status **429**, `type` ends in `rate-limited`.

## Cause

- The client, the user or the IP address has sent more requests than the rule allows. Reading and writing have separate limits.
- With `reason`: `quota`, a use of the AI has reached its limit of the day. Then only the next day helps, or a higher limit at the [use](../../benutzer/administration/ki/atrion_ai.md).

## What you can do

- Wait as many seconds as the header `Retry-After` says, then send the request again.
- For many records, use the batch call `POST /batch`: it counts as one request.
- An atrion Administrator sets the limits, see [Rate limits](../einrichten/rate-limits.md).

## Example

```json
{
  "type": "https://docs.atrion.ch/api/errors/rate-limited",
  "title": "…",
  "status": 429,
  "detail": "…",
  "instance": "…"
}
```

All error types: [Errors](index.md).
