---
description: "atrion API inbox_rule_read (GET /inbox_rules/{id}): Liest eine Regel des Eingangs über die Id, mit allen Feldern, die die API zeigt."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_rule_read

`GET /api/atrion/v1/inbox_rules/{id}`

Liest eine Regel des Eingangs über die Id, mit allen Feldern, die die API zeigt.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `inbox_rule_read` |
| Recht | atrion_inbox.group_inbox |
| Art | lesend |
| Operation | `inbox_rule.read` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
