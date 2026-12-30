---
description: "atrion API occupancy_search (GET /occupancies): Searches occupancies by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# occupancy_search

`GET /api/atrion/v1/occupancies`

Searches occupancies by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `occupancy_search` |
| Right | atrion User |
| Type | reading |
| Operation | `occupancy.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the occupancy. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |
| `at` | query |  | Key date: only occupancies on that day, e.g. the vacancies on 31 December. |

**Filters:** `filter[unit]`, `filter[property]`, `filter[mandate]`, `filter[kind]`, `filter[date_start][<=]`, `filter[date_start][>=]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[vacancy_reason]`, `filter[counts_vacant]`, `filter[origin]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`, `filter[lease]`. Operators as `filter[field][operator]`, several values separated by commas.
