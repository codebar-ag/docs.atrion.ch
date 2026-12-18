---
description: "atrion API postal_code_search (GET /postal_codes): Searches postal codes by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# postal_code_search

`GET /api/atrion/v1/postal_codes`

Searches postal codes by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `postal_code_search` |
| Right | atrion User |
| Type | reading |
| Operation | `postal_code.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the postal code. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[zip]`, `filter[additional_number]`, `filter[name]`, `filter[source]`, `filter[zip_type]`, `filter[canton]`, `filter[country]`, `filter[municipality]`, `filter[language]`, `filter[active]`. Operators as `filter[field][operator]`, several values separated by commas.
