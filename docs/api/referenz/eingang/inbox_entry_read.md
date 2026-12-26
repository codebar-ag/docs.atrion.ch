---
description: "atrion API inbox_entry_read (GET /inbox_entries/{id}): Liest einen Eintrag des Eingangs über die Id, mit allen Feldern, die die API zeigt."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_read

`GET /api/atrion/v1/inbox_entries/{id}`

Liest einen Eintrag des Eingangs über die Id, mit allen Feldern, die die API zeigt.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `inbox_entry_read` |
| Recht | atrion_inbox.group_inbox |
| Art | lesend |
| Operation | `inbox_entry.read` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
