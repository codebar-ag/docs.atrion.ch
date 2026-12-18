---
description: "atrion API building_search (GET /buildings): Searches buildings by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# building_search

`GET /api/atrion/v1/buildings`

Searches buildings by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `building_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `building.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the building. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |

**Filter:** `filter[property]`, `filter[mandate]`, `filter[name]`, `filter[street]`, `filter[zip]`, `filter[city]`, `filter[municipality]`, `filter[canton]`, `filter[egid]`, `filter[group]`, `filter[year_built]`, `filter[year_renovated]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
