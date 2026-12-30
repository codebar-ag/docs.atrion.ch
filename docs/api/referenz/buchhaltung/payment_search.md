---
description: "atrion API payment_search (GET /payments): Sucht Zahlungen nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# payment_search

`GET /api/atrion/v1/payments`

Sucht Zahlungen nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `payment_search` |
| Recht | account.group_account_invoice |
| Art | lesend |
| Operation | `payment.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen der Zahlung. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |
| `mandate` | Abfrage |  | Nur die Buchhaltung des Mandats mit dieser Id. |

**Filter:** `filter[number]`, `filter[direction]`, `filter[state]`, `filter[date]`, `filter[partner]`, `filter[amount]`, `filter[memo][ilike]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
