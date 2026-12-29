---
description: "Error insufficient-scope of the atrion REST API, HTTP 403: the cause, what you can do and what the answer looks like."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Insufficient scope

The token is valid, but not for this interface.

HTTP status **403**, `type` ends in `insufficient-scope`.

## Cause

- A token has the scope `atrion` for the REST API or the scope `mcp` for MCP. Here the other one arrived.

## What you can do

- Get a token with the scope named in the header `WWW-Authenticate`.

## Example

```json
{
  "type": "https://docs.atrion.ch/api/errors/insufficient-scope",
  "title": "…",
  "status": 403,
  "detail": "…",
  "instance": "…"
}
```

All error types: [Errors](index.md).
