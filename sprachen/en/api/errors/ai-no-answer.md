---
description: "Error ai-no-answer of the atrion REST API, HTTP 502: the cause, what you can do and what the answer looks like."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# No usable answer from the AI

The AI provider answered, but the answer cannot be used.

HTTP status **502**, `type` ends in `ai-no-answer`.

## Cause

- The answer is empty, cut off or cannot be read by the requested schema.
- The model refuses the question (`reason`: `declined`), or the question or answer is too long for it (`too_large`).

## What you can do

- Ask a shorter or clearer question. The same question can fail again.
- If you request data by a schema, simplify it.

## Example

```json
{
  "type": "https://docs.atrion.ch/api/errors/ai-no-answer",
  "title": "…",
  "status": 502,
  "detail": "…",
  "instance": "…"
}
```

All error types: [Errors](index.md).
