---
description: "atrion API journal_entry_search (GET /journal_entries): Sucht Rechnungen und Buchungen nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# journal_entry_search

`GET /api/atrion/v1/journal_entries`

Sucht Rechnungen und Buchungen nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `journal_entry_search` |
| Recht | account.group_account_invoice |
| Art | lesend |
| Operation | `journal_entry.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen der Rechnung oder Buchung. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |
| `mandate` | Abfrage |  | Nur die Buchhaltung des Mandats mit dieser Id. |

**Filter:** `filter[number]`, `filter[kind]`, `filter[state]`, `filter[payment_state]`, `filter[partner]`, `filter[date]`, `filter[invoice_date]`, `filter[date_due]`, `filter[reference]`, `filter[amount_total]`, `filter[amount_open]`, `filter[opening_balances]`, `filter[reversal_of]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
