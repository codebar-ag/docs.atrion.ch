---
description: "atrion API journal_entry_read (GET /journal_entries/{id}): Liest eine Rechnung oder Buchung über die Id, mit allen Feldern, die die API zeigt."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# journal_entry_read

`GET /api/atrion/v1/journal_entries/{id}`

Liest eine Rechnung oder Buchung über die Id, mit allen Feldern, die die API zeigt.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `journal_entry_read` |
| Recht | account.group_account_invoice |
| Art | lesend |
| Operation | `journal_entry.read` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
