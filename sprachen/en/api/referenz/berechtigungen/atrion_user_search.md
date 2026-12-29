---
description: "atrion API atrion_user_search (GET /atrion_users): Searches atrion users by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# atrion_user_search

`GET /api/atrion/v1/atrion_users`

Searches atrion users by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `atrion_user_search` |
| Right | atrion Administrator |
| Type | reading |
| Operation | `atrion_user.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the user. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[name]`, `filter[login]`, `filter[active]`, `filter[teams]`. Operators as `filter[field][operator]`, several values separated by commas.
