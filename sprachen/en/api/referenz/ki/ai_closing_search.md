---
description: "atrion API ai_closing_search (GET /ai_closings): Searches ai closings by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_closing_search

`GET /api/atrion/v1/ai_closings`

Searches ai closings by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `ai_closing_search` |
| Right | atrion Administrator |
| Type | reading |
| Operation | `ai_closing.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the monthly receipt of the AI usage. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[month]`. Operators as `filter[field][operator]`, several values separated by commas.
