---
description: "atrion API import_run_search (GET /import_runs): Searches import runs by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_search

`GET /api/atrion/v1/import_runs`

Searches import runs by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `import_run_search` |
| Right | atrion User |
| Type | reading |
| Operation | `import_run.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the import run. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[source]`, `filter[kind]`, `filter[state]`, `filter[date_start]`, `filter[date_end]`, `filter[user]`. Operators as `filter[field][operator]`, several values separated by commas.
