---
description: "Error unresolved-reference of the atrion REST API, HTTP 422: the cause, what you can do and what the answer looks like."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Unresolved reference

A `$ref` in the batch call points to nothing.

HTTP status **422**, `type` ends in `unresolved-reference`.

## Cause

- The entry with this `ref` comes later, has failed or is missing.
- The `pointer` points to a place that does not exist in its output.

## What you can do

- Put entries that others refer to first. `errors[]` names the field with the reference.
- If the entry before it failed, fix that error first. More under [Writing](../grundlagen.md#writing).

## Example

```json
{
  "type": "https://docs.atrion.ch/api/errors/unresolved-reference",
  "title": "…",
  "status": 422,
  "detail": "…",
  "instance": "…",
  "errors": [{"field": "input.property", "text": "unknown reference 'p1'"}]
}
```

All error types: [Errors](index.md).
