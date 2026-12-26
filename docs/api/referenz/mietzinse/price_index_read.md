---
description: "atrion API price_index_read (GET /price_indexes/{id}): Liest einen Wert des Landesindex der Konsumentenpreise über die Id, mit allen Feldern, die die API zeigt."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# price_index_read

`GET /api/atrion/v1/price_indexes/{id}`

Liest einen Wert des Landesindex der Konsumentenpreise über die Id, mit allen Feldern, die die API zeigt.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `price_index_read` |
| Recht | atrion User |
| Art | lesend |
| Operation | `price_index.read` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
