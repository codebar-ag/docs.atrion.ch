---
description: "atrion API ai_model_search (GET /ai_models): Searches AI models by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_model_search

`GET /api/atrion/v1/ai_models`

Searches AI models by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `ai_model_search` |
| Right | atrion Administrator |
| Type | reading |
| Operation | `ai_model.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the AI model. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[provider]`, `filter[name]`, `filter[listed]`, `filter[withdrawn]`, `filter[category]`. Operators as `filter[field][operator]`, several values separated by commas.
