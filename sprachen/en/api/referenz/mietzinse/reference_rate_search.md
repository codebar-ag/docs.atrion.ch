---
description: "atrion API reference_rate_search (GET /reference_rates): Searches reference rates by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# reference_rate_search

`GET /api/atrion/v1/reference_rates`

Searches reference rates by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `reference_rate_search` |
| Right | atrion User |
| Type | reading |
| Operation | `reference_rate.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the mortgage reference interest rate. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[rate]`, `filter[valid_from]`, `filter[active]`. Operators as `filter[field][operator]`, several values separated by commas.
