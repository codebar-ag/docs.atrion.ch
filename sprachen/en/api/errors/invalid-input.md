---
description: "Error invalid-input of the atrion REST API, HTTP 422: the cause, what you can do and what the answer looks like."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Invalid input

One or more fields do not match the schema of the operation.

HTTP status **422**, `type` ends in `invalid-input`.

## Cause

- A required field is missing, a value has the wrong type or a field does not exist. `errors[]` names each field with `field` and `text`.
- A number stands where an id belongs: the API names records with a UUID.
- A correction (`correct`) comes without a note in the field `correction_note`.
- A query parameter appears twice. Only `filter[…]` may be repeated.

## What you can do

- Correct all fields in `errors[]` at once. With `?dry_run=true` you check without saving.
- The fields of every operation are in the [reference](../referenz/index.md).

## Example

```json
{
  "type": "https://docs.atrion.ch/api/errors/invalid-input",
  "title": "…",
  "status": 422,
  "detail": "…",
  "instance": "…",
  "errors": [{"field": "date_start", "text": "is required"}]
}
```

All error types: [Errors](index.md).
