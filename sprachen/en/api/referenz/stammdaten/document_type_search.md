---
description: "atrion API document_type_search (GET /document_types): Searches document types by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_type_search

`GET /api/atrion/v1/document_types`

Searches document types by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `document_type_search` |
| Right | atrion User |
| Type | reading |
| Operation | `document_type.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the document type. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[code]`, `filter[name]`, `filter[allow_mandate]`, `filter[allow_property]`, `filter[allow_building]`, `filter[allow_unit]`, `filter[allow_lease]`, `filter[allow_party]`, `filter[active]`. Operators as `filter[field][operator]`, several values separated by commas.
