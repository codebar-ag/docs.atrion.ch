---
description: "atrion API mandate_search (GET /mandates): Searches mandates by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_search

`GET /api/atrion/v1/mandates`

Searches mandates by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `mandate_search` |
| Right | atrion User |
| Type | reading |
| Operation | `mandate.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the mandate. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[number]`, `filter[name]`, `filter[type]`, `filter[state]`, `filter[active]`, `filter[date_start]`, `filter[date_end]`, `filter[termination_date][<=]`, `filter[termination_date][>=]`, `filter[termination_date][is_null]`, `filter[termination_reason]`, `filter[management_unit]`, `filter[teams]`, `filter[management_scope]`, `filter[vat_option]`, `filter[vat_liable]`, `filter[vat_liable_start][<=]`, `filter[vat_liable_start][>=]`, `filter[vat_liable_start][is_null]`, `filter[vat_period]`, `filter[zip]`, `filter[city]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operators as `filter[field][operator]`, several values separated by commas.
