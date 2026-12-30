---
description: "atrion API journal_item_search (GET /journal_items): Searches journal items by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# journal_item_search

`GET /api/atrion/v1/journal_items`

Searches journal items by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `journal_item_search` |
| Right | account.group_account_invoice |
| Type | reading |
| Operation | `journal_item.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the journal item. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |
| `mandate` | query |  | Only the books of the mandate with this id. |

**Filters:** `filter[entry]`, `filter[state]`, `filter[date]`, `filter[label][ilike]`, `filter[account]`, `filter[partner]`, `filter[debit]`, `filter[credit]`, `filter[date_due]`, `filter[reconciled]`, `filter[property]`, `filter[lease]`, `filter[unit_ownership]`. Operators as `filter[field][operator]`, several values separated by commas.
