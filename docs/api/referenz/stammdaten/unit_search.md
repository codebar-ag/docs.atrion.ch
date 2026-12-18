---
description: "atrion API unit_search (GET /units): Searches units by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_search

`GET /api/atrion/v1/units`

Searches units by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `unit_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `unit.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the unit. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |
| `at` | Abfrage |  | Key date: only units that exist on that day, e.g. the units on 31 December. |

**Filter:** `filter[property]`, `filter[mandate]`, `filter[building]`, `filter[number]`, `filter[full_number]`, `filter[name]`, `filter[type]`, `filter[usage]`, `filter[floor]`, `filter[rooms]`, `filter[area_m2]`, `filter[ewid]`, `filter[oto_id]`, `filter[vacancy_reason]`, `filter[occupancy_state]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
