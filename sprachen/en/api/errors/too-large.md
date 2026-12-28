---
description: "Error too-large of the atrion REST API, HTTP 413: the cause, what you can do and what the answer looks like."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Request too large

The body of the request is larger than the server accepts.

HTTP status **413**, `type` ends in `too-large`.

## Cause

- Usually the request holds a large file, or a batch call with a lot of content.
- The REST API accepts at most 64 MB per request, MCP at most 1 MB per message.

## What you can do

- Split the batch call into several. `POST /batch` takes at most 500 entries per call.
- Make the file smaller before you send it.

## Example

```json
{
  "type": "https://docs.atrion.ch/api/errors/too-large",
  "title": "…",
  "status": 413,
  "detail": "…",
  "instance": "…"
}
```

All error types: [Errors](index.md).
