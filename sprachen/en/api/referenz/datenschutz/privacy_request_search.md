---
description: "atrion API privacy_request_search (GET /privacy_requests): Searches privacy requests by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_search

`GET /api/atrion/v1/privacy_requests`

Searches privacy requests by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `privacy_request_search` |
| Right | atrion_privacy.group_person_export |
| Type | reading |
| Operation | `privacy_request.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the number and the name of the person. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[number]`, `filter[kind]`, `filter[contact]`, `filter[date_received]`, `filter[date_due]`, `filter[responsible]`, `filter[state]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operators as `filter[field][operator]`, several values separated by commas.
