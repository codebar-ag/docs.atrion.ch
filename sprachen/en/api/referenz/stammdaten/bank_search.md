---
description: "atrion API bank_search (GET /banks): Searches banks by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# bank_search

`GET /api/atrion/v1/banks`

Searches banks by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `bank_search` |
| Right | atrion User |
| Type | reading |
| Operation | `bank.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the bank of the bank master. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[iid]`, `filter[name]`, `filter[bic]`, `filter[type]`, `filter[qr_iid]`, `filter[zip]`, `filter[city]`, `filter[country]`, `filter[merged]`, `filter[active]`. Operators as `filter[field][operator]`, several values separated by commas.
