---
description: "Error not-found of the atrion REST API, HTTP 404: the cause, what you can do and what the answer looks like."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Not found

The record does not exist, or you may not see it.

HTTP status **404**, `type` ends in `not-found`.

## Cause

- The id is wrong, or the record is in a mandate the user or the client does not see.
- atrion does not tell the two cases apart on purpose: that way an id does not reveal what exists.

## What you can do

- Find the record in the list, for example `GET /mandates`, and take the id from there.
- If it is missing from the list, check which mandates the client may see.

## Example

```json
{
  "type": "https://docs.atrion.ch/api/errors/not-found",
  "title": "…",
  "status": 404,
  "detail": "…",
  "instance": "…"
}
```

All error types: [Errors](index.md).
