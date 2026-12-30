---
description: "atrion API mandate_bank_account_search (GET /mandate_bank_accounts): Searches mandate bank accounts by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_bank_account_search

`GET /api/atrion/v1/mandate_bank_accounts`

Searches mandate bank accounts by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `mandate_bank_account_search` |
| Right | atrion User |
| Type | reading |
| Operation | `mandate_bank_account.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the bank account of a mandate. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[confirmed]`, `filter[date_end][is_null]`, `filter[date_end][<]`, `filter[date_end][>=]`. Operators as `filter[field][operator]`, several values separated by commas.
