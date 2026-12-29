---
description: "Error ai-not-configured of the atrion REST API, HTTP 409: the cause, what you can do and what the answer looks like."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# AI not configured

The use of AI is not ready in atrion.

HTTP status **409**, `type` ends in `ai-not-configured`.

## Cause

- No AI provider is set up, or its key was refused or has expired. `reason` names the cause, for example `provider_key_refused`.

## What you can do

- `detail` says what to do in atrion. An atrion Administrator sets up the provider in the **AI** app, see [AI](../../benutzer/administration/ki/atrion_ai.md).

## Example

```json
{
  "type": "https://docs.atrion.ch/api/errors/ai-not-configured",
  "title": "…",
  "status": 409,
  "detail": "…",
  "instance": "…",
  "reason": "provider_key_refused"
}
```

All error types: [Errors](index.md).
