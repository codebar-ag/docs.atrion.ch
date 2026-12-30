---
description: "atrion API rent_search (GET /rents): Searches rents by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_search

`GET /api/atrion/v1/rents`

Searches rents by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `rent_search` |
| Right | atrion User |
| Type | reading |
| Operation | `rent.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the rent. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |
| `at` | query |  | Key date: only the rents that hold on that day, e.g. on 1 April. |

**Filters:** `filter[lease]`, `filter[unit]`, `filter[property]`, `filter[mandate]`, `filter[date_start]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[state]`, `filter[reason]`, `filter[is_step]`, `filter[is_contested]`, `filter[is_proposal]`, `filter[net]`, `filter[gross]`, `filter[active]`, `filter[reference_rate]`, `filter[index_month]`, `filter[cost_date]`, `filter[reference_rate_possible]`, `filter[has_reservation]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operators as `filter[field][operator]`, several values separated by commas.
