---
description: "atrion API payment_search (GET /payments): Searches payments by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# payment_search

`GET /api/atrion/v1/payments`

Searches payments by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `payment_search` |
| Right | account.group_account_invoice |
| Type | reading |
| Operation | `payment.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the payment. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |
| `mandate` | query |  | Only the books of the mandate with this id. |

**Filters:** `filter[number]`, `filter[direction]`, `filter[state]`, `filter[date]`, `filter[partner]`, `filter[amount]`, `filter[memo][ilike]`. Operators as `filter[field][operator]`, several values separated by commas.
