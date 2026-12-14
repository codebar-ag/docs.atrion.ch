---
description: "atrion API contact_read (GET /contacts/{id}): Reads one contact by its id with all fields the API shows."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_read

`GET /api/atrion/v1/contacts/{id}`

Reads one contact by its id with all fields the API shows.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `contact_read` |
| Recht | atrion User |
| Art | lesend |
| Operation | `contact.read` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
