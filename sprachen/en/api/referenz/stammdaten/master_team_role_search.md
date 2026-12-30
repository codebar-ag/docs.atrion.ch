---
description: "atrion API master_team_role_search (GET /master_team_roles): Searches master team roles by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_team_role_search

`GET /api/atrion/v1/master_team_roles`

Searches master team roles by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `master_team_role_search` |
| Right | atrion User |
| Type | reading |
| Operation | `master_team_role.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the role in a team. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[code]`, `filter[name]`, `filter[active]`, `filter[is_responsible]`, `filter[is_clerk]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operators as `filter[field][operator]`, several values separated by commas.
