---
description: "atrion API quality_check_search (GET /quality_checks): Searches quality checks by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_check_search

`GET /api/atrion/v1/quality_checks`

Searches quality checks by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `quality_check_search` |
| Right | atrion Administrator |
| Type | reading |
| Operation | `quality_check.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the data check. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[code]`, `filter[category]`, `filter[source]`, `filter[enabled]`, `filter[interval]`, `filter[last_run_at][is_null]`, `filter[last_run_at][<]`, `filter[last_run_at][>=]`, `filter[last_error][is_null]`, `filter[run_requested]`. Operators as `filter[field][operator]`, several values separated by commas.
