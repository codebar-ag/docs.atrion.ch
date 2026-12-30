---
description: "atrion API document_search (GET /documents): Searches documents by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_search

`GET /api/atrion/v1/documents`

Searches documents by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `document_search` |
| Right | atrion User |
| Type | reading |
| Operation | `document.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name, the text of the file, the reference, the type, the sender and the records. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |
| `record` | query |  | Only the documents of this record and of what lies below it, e.g. of a property with its units. |

**Filters:** `filter[reference]`, `filter[name]`, `filter[type]`, `filter[origin]`, `filter[signed]`, `filter[date]`, `filter[valid_until][is_null]`, `filter[valid_until][<]`, `filter[valid_until][<=]`, `filter[valid_until][>]`, `filter[valid_until][>=]`, `filter[sender]`, `filter[retain_until][is_null]`, `filter[retain_until][<]`, `filter[retain_until][>=]`, `filter[active]`. Operators as `filter[field][operator]`, several values separated by commas.
