---
description: "atrion API journal_item_read (GET /journal_items/{id}): Liest eine Buchungszeile über die Id, mit allen Feldern, die die API zeigt."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# journal_item_read

`GET /api/atrion/v1/journal_items/{id}`

Liest eine Buchungszeile über die Id, mit allen Feldern, die die API zeigt.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `journal_item_read` |
| Recht | account.group_account_invoice |
| Art | lesend |
| Operation | `journal_item.read` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
