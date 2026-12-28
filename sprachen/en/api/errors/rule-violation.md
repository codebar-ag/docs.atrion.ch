---
description: "Error rule-violation of the atrion REST API, HTTP 422: the cause, what you can do and what the answer looks like."
---

<!-- Erzeugt von scripts/gen_fehler.py aus scripts/fehler_texte.py, nicht von Hand ändern. -->

# Business rule violated

The input is well-formed, but a rule of atrion does not allow it.

HTTP status **422**, `type` ends in `rule-violation`.

## Cause

- For example two periods overlap, or something prevents archiving. `errors[]` names all reasons at once.
- A key field, such as the number of a property, is to change although the record is no longer a draft: then atrion requires a reason in the field `reason`.
- A correction comes without a note: every correction of history needs one, in the field `note`.

## What you can do

- Resolve the reasons given and send the request again. The texts come in the language of the user and are fit to be shown.
- The same rule applies in the web interface and through MCP. There is no way around it.

## Example

```json
{
  "type": "https://docs.atrion.ch/api/errors/rule-violation",
  "title": "…",
  "status": 422,
  "detail": "…",
  "instance": "…",
  "errors": [{"field": "reason", "text": "…"}]
}
```

All error types: [Errors](index.md).
