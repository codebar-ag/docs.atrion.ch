---
description: "atrion API document_enclosure_search (GET /document_enclosures): Searches document enclosures by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_enclosure_search

`GET /api/atrion/v1/document_enclosures`

Searches document enclosures by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `document_enclosure_search` |
| Right | atrion User |
| Type | reading |
| Operation | `document_enclosure.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the enclosure. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[name]`, `filter[edition]`, `filter[language]`, `filter[active]`. Operators as `filter[field][operator]`, several values separated by commas.
