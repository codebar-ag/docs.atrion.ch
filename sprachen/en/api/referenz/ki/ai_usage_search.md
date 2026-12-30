---
description: "atrion API ai_usage_search (GET /ai_usages): Searches AI usages by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_usage_search

`GET /api/atrion/v1/ai_usages`

Searches AI usages by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `ai_usage_search` |
| Right | atrion Administrator |
| Type | reading |
| Operation | `ai_usage.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the AI token usage. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[called_at][>=]`, `filter[called_at][<]`, `filter[use]`, `filter[kind]`, `filter[provider]`, `filter[model]`, `filter[day][>=]`, `filter[day][<]`, `filter[cost_state]`, `filter[user]`, `filter[client]`, `filter[source]`, `filter[status]`, `filter[record_model]`. Operators as `filter[field][operator]`, several values separated by commas.
