---
description: "Error unauthorized of the atrion REST API, HTTP 401: the cause, what you can do and what the answer looks like."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Unauthorized

The access token is missing, invalid or expired.

HTTP status **401**, `type` ends in `unauthorized`.

## Cause

- The header `Authorization: Bearer <token>` is missing.
- The token has expired, was revoked or was issued for something else, for example for MCP instead of the REST API.
- An Odoo API key or a browser session was used instead of a token. The REST API accepts neither.

## What you can do

- Get a new token, see [Signing in](../grundlagen.md#authentication), and repeat the request.
- The header `WWW-Authenticate` says where your program signs in.

## Example

```json
{
  "type": "https://docs.atrion.ch/api/errors/unauthorized",
  "title": "…",
  "status": 401,
  "detail": "…",
  "instance": "…"
}
```

All error types: [Errors](index.md).
