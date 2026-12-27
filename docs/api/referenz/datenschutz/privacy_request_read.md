---
description: "atrion API privacy_request_read (GET /privacy_requests/{id}): Liest ein Datenschutzbegehren über die Id, mit allen Feldern, die die API zeigt."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_read

`GET /api/atrion/v1/privacy_requests/{id}`

Liest ein Datenschutzbegehren über die Id, mit allen Feldern, die die API zeigt.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `privacy_request_read` |
| Recht | atrion_privacy.group_person_export |
| Art | lesend |
| Operation | `privacy_request.read` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
