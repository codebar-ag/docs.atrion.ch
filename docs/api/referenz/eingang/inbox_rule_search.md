---
description: "atrion API inbox_rule_search (GET /inbox_rules): Sucht Regeln des Eingangs nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_rule_search

`GET /api/atrion/v1/inbox_rules`

Sucht Regeln des Eingangs nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `inbox_rule_search` |
| Recht | atrion_inbox.group_inbox |
| Art | lesend |
| Operation | `inbox_rule.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen der Regel des Eingangs. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[document_type]`, `filter[filing]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
