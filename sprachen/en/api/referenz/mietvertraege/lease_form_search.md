---
description: "atrion API lease_form_search (GET /lease_forms): Searches lease forms by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_form_search

`GET /api/atrion/v1/lease_forms`

Searches lease forms by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `lease_form_search` |
| Right | atrion User |
| Type | reading |
| Operation | `lease_form.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the cantonal form for the initial rent. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[code]`, `filter[name]`, `filter[canton]`, `filter[active]`, `filter[language]`, `filter[date_start]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[delivery]`. Operators as `filter[field][operator]`, several values separated by commas.
