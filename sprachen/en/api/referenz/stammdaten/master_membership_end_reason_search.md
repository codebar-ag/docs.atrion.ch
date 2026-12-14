---
description: "atrion API master_membership_end_reason_search (GET /master_membership_end_reasons): Searches master membership end reasons by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_membership_end_reason_search

`GET /api/atrion/v1/master_membership_end_reasons`

Searches master membership end reasons by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | REST only |
| Right | atrion User |
| Type | reading |
| Operation | `master_membership_end_reason.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the membership end reason. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[code]`, `filter[name]`, `filter[active]`. Operators as `filter[field][operator]`, several values separated by commas.
