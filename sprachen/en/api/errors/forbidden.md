---
description: "Error forbidden of the atrion REST API, HTTP 403: the cause, what you can do and what the answer looks like."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Forbidden

The user or the client may not run this operation.

HTTP status **403**, `type` ends in `forbidden`.

## Cause

- The role for the operation is missing: `detail` names it, for example **atrion Administrator**.
- The client is set to **Read only**, or the operation is not enabled for it.

## What you can do

- Ask an atrion Administrator to check the role of the user or what the client may do, see [Creating an API client](../einrichten/api-client-anlegen.md).
- A new token changes nothing as long as the rights stay the same.

## Example

```json
{
  "type": "https://docs.atrion.ch/api/errors/forbidden",
  "title": "…",
  "status": 403,
  "detail": "…",
  "instance": "…"
}
```

All error types: [Errors](index.md).
