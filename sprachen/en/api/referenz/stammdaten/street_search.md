---
description: "atrion API street_search (GET /streets): Searches streets by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# street_search

`GET /api/atrion/v1/streets`

Searches streets by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `street_search` |
| Right | atrion User |
| Type | reading |
| Operation | `street.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the street of Swiss Post. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[zip]`, `filter[name]`, `filter[kind]`. Operators as `filter[field][operator]`, several values separated by commas.
