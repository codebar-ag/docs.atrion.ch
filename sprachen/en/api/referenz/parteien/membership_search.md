---
description: "atrion API membership_search (GET /memberships): Searches memberships by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_search

`GET /api/atrion/v1/memberships`

Searches memberships by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `membership_search` |
| Right | atrion User |
| Type | reading |
| Operation | `membership.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the membership. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |
| `at` | query |  | Key date: only memberships active on that day, e.g. who was a member on 1 March 2027. |

**Filters:** `filter[party]`, `filter[contact]`, `filter[role]`, `filter[date_start][is_null]`, `filter[date_start][<=]`, `filter[date_start][>=]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[end_reason]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operators as `filter[field][operator]`, several values separated by commas.
