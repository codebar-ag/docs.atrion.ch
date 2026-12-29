---
description: "Error ai-unavailable of the atrion REST API, HTTP 502: the cause, what you can do and what the answer looks like."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# AI provider does not answer

The AI provider is set up but does not answer at the moment.

HTTP status **502**, `type` ends in `ai-unavailable`.

## Cause

- The provider cannot be reached, is overloaded or takes too long, or the credit there is used up. `reason` says why, see [Questions to the AI](../grundlagen.md#questions-to-the-ai).

## What you can do

- Send the same question again later.
- If it stays that way, an atrion Administrator checks the provider in the **AI** app, see [AI](../../benutzer/administration/ki/atrion_ai.md).

## Example

```json
{
  "type": "https://docs.atrion.ch/api/errors/ai-unavailable",
  "title": "…",
  "status": 502,
  "detail": "…",
  "instance": "…"
}
```

All error types: [Errors](index.md).
