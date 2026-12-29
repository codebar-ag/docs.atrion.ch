---
description: "Error unknown-operation of the atrion REST API, HTTP 404: the cause, what you can do and what the answer looks like."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Unknown operation

This path, this operation or this version does not exist.

HTTP status **404**, `type` ends in `unknown-operation`.

## Cause

- The path or the name of the operation is misspelt.
- The header `atrion-Version` names a version that does not exist.
- The module with this operation is not installed on the instance.

## What you can do

- Compare with the [reference](../referenz/index.md) or with the description of your instance at `/api/atrion/v1/openapi.json`.

## Example

```json
{
  "type": "https://docs.atrion.ch/api/errors/unknown-operation",
  "title": "…",
  "status": 404,
  "detail": "…",
  "instance": "…"
}
```

All error types: [Errors](index.md).
