---
description: "atrion API occupancy_search (GET /occupancies): Searches occupancies by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# occupancy_search

`GET /api/atrion/v1/occupancies`

Searches occupancies by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `occupancy_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `occupancy.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the occupancy. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |
| `at` | Abfrage |  | Key date: only occupancies on that day, e.g. the vacancies on 31 December. |

**Filter:** `filter[unit]`, `filter[property]`, `filter[mandate]`, `filter[kind]`, `filter[date_start]`, `filter[date_end]`, `filter[vacancy_reason]`, `filter[counts_vacant]`, `filter[origin]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
