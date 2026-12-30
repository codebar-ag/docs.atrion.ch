---
description: "atrion API address_search (GET /addresses): Searches addresses by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# address_search

`GET /api/atrion/v1/addresses`

Searches addresses by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `address_search` |
| Right | atrion User |
| Type | reading |
| Operation | `address.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the address. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[contact]`, `filter[type]`, `filter[street][ilike]`, `filter[zip]`, `filter[city]`, `filter[canton]`, `filter[municipality]`, `filter[country]`, `filter[date_start][<=]`, `filter[date_start][>=]`, `filter[date_start][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[date_end][is_null]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operators as `filter[field][operator]`, several values separated by commas.
