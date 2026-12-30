---
description: "atrion API house_knowledge_search (GET /house_knowledge): Searches house knowledge by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# house_knowledge_search

`GET /api/atrion/v1/house_knowledge`

Searches house knowledge by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `house_knowledge_search` |
| Right | atrion Administrator |
| Type | reading |
| Operation | `house_knowledge.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the title and the text. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[name]`, `filter[text][ilike]`, `filter[management_unit]`, `filter[date]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operators as `filter[field][operator]`, several values separated by commas.
