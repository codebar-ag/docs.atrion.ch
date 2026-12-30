---
description: "atrion API unit_search (GET /units): Searches units by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_search

`GET /api/atrion/v1/units`

Searches units by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `unit_search` |
| Right | atrion User |
| Type | reading |
| Operation | `unit.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the unit. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |
| `at` | query |  | Key date: only units that exist on that day, e.g. the units on 31 December. |

**Filters:** `filter[property]`, `filter[mandate]`, `filter[building]`, `filter[number]`, `filter[full_number]`, `filter[name]`, `filter[type]`, `filter[usage]`, `filter[floor]`, `filter[rooms]`, `filter[area_m2][<]`, `filter[area_m2][<=]`, `filter[area_m2][>]`, `filter[area_m2][>=]`, `filter[fit_out_standard]`, `filter[equipment]`, `filter[ewid]`, `filter[oto_id]`, `filter[vacancy_reason]`, `filter[occupancy_state]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operators as `filter[field][operator]`, several values separated by commas.
