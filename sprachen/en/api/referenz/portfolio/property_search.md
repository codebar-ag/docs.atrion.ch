---
description: "atrion API property_search (GET /properties): Searches properties by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_search

`GET /api/atrion/v1/properties`

Searches properties by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `property_search` |
| Right | atrion User |
| Type | reading |
| Operation | `property.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the property. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[mandate]`, `filter[number]`, `filter[name]`, `filter[street]`, `filter[zip]`, `filter[city]`, `filter[municipality]`, `filter[canton]`, `filter[type]`, `filter[ownership_form]`, `filter[egrid]`, `filter[state]`, `filter[active]`, `filter[analytic_account]`, `filter[date_start]`, `filter[date_end]`, `filter[vat_option]`, `filter[vat_option_start]`, `filter[vat_option_end]`, `filter[vat_option_art22]`, `filter[vat_option_full]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operators as `filter[field][operator]`, several values separated by commas.
