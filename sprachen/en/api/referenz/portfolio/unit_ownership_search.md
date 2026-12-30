---
description: "atrion API unit_ownership_search (GET /unit_ownerships): Searches unit ownerships by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_ownership_search

`GET /api/atrion/v1/unit_ownerships`

Searches unit ownerships by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `unit_ownership_search` |
| Right | atrion User |
| Type | reading |
| Operation | `unit_ownership.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the owner of a unit. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |
| `at` | query |  | Key date: only ownership on that day, e.g. who owned the unit on 31 December. |

**Filters:** `filter[unit]`, `filter[property]`, `filter[party]`, `filter[share_percent]`, `filter[date_start][<=]`, `filter[date_start][>=]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[owner_occupied]`, `filter[end_reason]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operators as `filter[field][operator]`, several values separated by commas.
