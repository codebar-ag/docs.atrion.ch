---
description: "atrion API journal_item_search (GET /journal_items): Sucht Buchungszeilen nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# journal_item_search

`GET /api/atrion/v1/journal_items`

Sucht Buchungszeilen nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `journal_item_search` |
| Recht | account.group_account_invoice |
| Art | lesend |
| Operation | `journal_item.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen der Buchungszeile. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |
| `mandate` | Abfrage |  | Nur die Buchhaltung des Mandats mit dieser Id. |

**Filter:** `filter[entry]`, `filter[state]`, `filter[date]`, `filter[label][ilike]`, `filter[account]`, `filter[partner]`, `filter[debit]`, `filter[credit]`, `filter[date_due]`, `filter[reconciled]`, `filter[property]`, `filter[lease]`, `filter[unit_ownership]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
