---
description: "atrion API setting_search (GET /settings): Searches settings by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# setting_search

`GET /api/atrion/v1/settings`

Searches settings by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `setting_search` |
| Right | atrion Administrator |
| Type | reading |
| Operation | `setting.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the setting. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[key]`, `filter[name]`, `filter[type]`, `filter[per_mandate]`. Operators as `filter[field][operator]`, several values separated by commas.
