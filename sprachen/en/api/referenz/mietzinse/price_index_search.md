---
description: "atrion API price_index_search (GET /price_indexes): Searches price indexes by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# price_index_search

`GET /api/atrion/v1/price_indexes`

Searches price indexes by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `price_index_search` |
| Right | atrion User |
| Type | reading |
| Operation | `price_index.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the consumer price index (LIK). |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[month]`, `filter[base_month]`, `filter[active]`. Operators as `filter[field][operator]`, several values separated by commas.
