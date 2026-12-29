---
description: "Error conflict of the atrion REST API, HTTP 409: the cause, what you can do and what the answer looks like."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Conflict

The request contradicts a record that already exists.

HTTP status **409**, `type` ends in `conflict`.

## Cause

- A record with the same import key (`import_source` and `import_internal_key`) already exists.
- A value that may exist only once is already taken.

## What you can do

- Read the existing record and decide whether you want to change it. `detail` says what it is about.
- Do not repeat the request unchanged.

## Example

```json
{
  "type": "https://docs.atrion.ch/api/errors/conflict",
  "title": "…",
  "status": 409,
  "detail": "…",
  "instance": "…"
}
```

All error types: [Errors](index.md).
