---
description: "atrion API document_template_search (GET /document_templates): Searches document templates by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_search

`GET /api/atrion/v1/document_templates`

Searches document templates by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `document_template_search` |
| Right | atrion User |
| Type | reading |
| Operation | `document_template.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the document template. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |
| `released` | query |  | True: only templates documents can be made from. |

**Filters:** `filter[name]`, `filter[document_type]`, `filter[layout]`, `filter[model]`, `filter[state]`, `filter[active]`. Operators as `filter[field][operator]`, several values separated by commas.
