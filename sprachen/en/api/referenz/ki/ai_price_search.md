---
description: "atrion API ai_price_search (GET /ai_prices): Searches AI prices by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_price_search

`GET /api/atrion/v1/ai_prices`

Searches AI prices by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `ai_price_search` |
| Right | atrion Administrator |
| Type | reading |
| Operation | `ai_price.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the AI price. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[provider]`, `filter[model]`, `filter[date_start][>=]`, `filter[date_start][<]`, `filter[active]`. Operators as `filter[field][operator]`, several values separated by commas.
