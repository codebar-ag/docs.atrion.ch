---
description: "atrion API lease_termination_search (GET /lease_terminations): Searches lease terminations by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_termination_search

`GET /api/atrion/v1/lease_terminations`

Searches lease terminations by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `lease_termination_search` |
| Right | atrion User |
| Type | reading |
| Operation | `lease_termination.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the termination of a lease. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[lease]`, `filter[terminated_by]`, `filter[kind]`, `filter[reason]`, `filter[date_received][is_null]`, `filter[date_received][<=]`, `filter[date_received][>=]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[date_returned][is_null]`, `filter[date_returned][<=]`, `filter[date_returned][>=]`, `filter[date_withdrawn][is_null]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operators as `filter[field][operator]`, several values separated by commas.
