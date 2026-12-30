---
description: "atrion API target_rent_search (GET /target_rents): Searches target rents by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_search

`GET /api/atrion/v1/target_rents`

Searches target rents by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `target_rent_search` |
| Right | atrion User |
| Type | reading |
| Operation | `target_rent.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the target rent. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |
| `at` | query |  | Key date: only the target rents that hold on that day, e.g. on 1 April. |

**Filters:** `filter[unit]`, `filter[property]`, `filter[mandate]`, `filter[date_start][<=]`, `filter[date_start][>=]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[net]`, `filter[gross]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operators as `filter[field][operator]`, several values separated by commas.
