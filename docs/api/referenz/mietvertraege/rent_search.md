---
description: "atrion API rent_search (GET /rents): Sucht Mietzinse nach Filter, Freitext und Sortierung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_search

`GET /api/atrion/v1/rents`

Sucht Mietzinse nach Filter, Freitext und Sortierung. Gibt eine Seite und einen Cursor für die nächste zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `rent_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `rent.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Freitext, gesucht im Namen des Mietzinses. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |
| `at` | Abfrage |  | Stichtag: nur die Mietzinse, die an diesem Tag gelten, z. B. am 1. April. |

**Filter:** `filter[lease]`, `filter[unit]`, `filter[property]`, `filter[mandate]`, `filter[date_start]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[state]`, `filter[reason]`, `filter[is_step]`, `filter[is_contested]`, `filter[is_proposal]`, `filter[net]`, `filter[gross]`, `filter[active]`, `filter[reference_rate]`, `filter[index_month]`, `filter[cost_date]`, `filter[reference_rate_possible]`, `filter[has_reservation]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
