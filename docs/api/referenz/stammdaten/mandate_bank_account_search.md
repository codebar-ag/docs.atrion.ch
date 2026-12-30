---
description: "atrion API mandate_bank_account_search (GET /mandate_bank_accounts): Sucht Bankkonten der Mandate nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_bank_account_search

`GET /api/atrion/v1/mandate_bank_accounts`

Sucht Bankkonten der Mandate nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `mandate_bank_account_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `mandate_bank_account.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen des Bankkontos eines Mandats. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[confirmed]`, `filter[date_end][is_null]`, `filter[date_end][<]`, `filter[date_end][>=]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
