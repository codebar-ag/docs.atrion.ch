---
description: "atrion API lease_form_read (GET /lease_forms/{id}): Liest ein kantonales Formular für den Anfangsmietzins über die Id, mit allen Feldern, die die API zeigt."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_form_read

`GET /api/atrion/v1/lease_forms/{id}`

Liest ein kantonales Formular für den Anfangsmietzins über die Id, mit allen Feldern, die die API zeigt.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_form_read` |
| Recht | atrion User |
| Art | lesend |
| Operation | `lease_form.read` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
