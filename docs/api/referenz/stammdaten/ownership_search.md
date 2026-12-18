---
description: "atrion API ownership_search (GET /ownerships): Searches ownerships by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ownership_search

`GET /api/atrion/v1/ownerships`

Searches ownerships by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `ownership_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `ownership.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the ownership. |
| `sort` | Abfrage |  | Feld, nach dem sortiert wird; ein vorangestelltes Minus sortiert absteigend. |
| `limit` | Abfrage |  | Einträge je Seite, höchstens 200. |
| `cursor` | Abfrage |  | next_cursor der vorigen Seite, um die nächste zu holen. |
| `at` | Abfrage |  | Key date: only ownership on that day, e.g. who owned the property on 1 January. |

**Filter:** `filter[property]`, `filter[mandate]`, `filter[party]`, `filter[share]`, `filter[date_start]`, `filter[date_end]`, `filter[is_lessor]`, `filter[end_reason]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
