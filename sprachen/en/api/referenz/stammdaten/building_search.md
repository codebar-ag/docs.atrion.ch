---
description: "atrion API building_search (GET /buildings): Searches buildings by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# building_search

`GET /api/atrion/v1/buildings`

Searches buildings by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `building_search` |
| Right | atrion User |
| Type | reading |
| Operation | `building.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the building. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[property]`, `filter[mandate]`, `filter[name]`, `filter[street]`, `filter[zip]`, `filter[city]`, `filter[municipality]`, `filter[canton]`, `filter[egid]`, `filter[group]`, `filter[year_built]`, `filter[year_renovated]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operators as `filter[field][operator]`, several values separated by commas.
