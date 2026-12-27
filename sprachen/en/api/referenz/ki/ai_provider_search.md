---
description: "atrion API ai_provider_search (GET /ai_providers): Searches ai providers by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_search

`GET /api/atrion/v1/ai_providers`

Searches ai providers by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `ai_provider_search` |
| Right | atrion Administrator |
| Type | reading |
| Operation | `ai_provider.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the AI provider. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[name]`, `filter[kind]`, `filter[personal_data_allowed]`, `filter[status]`, `filter[key_set]`, `filter[active]`. Operators as `filter[field][operator]`, several values separated by commas.
