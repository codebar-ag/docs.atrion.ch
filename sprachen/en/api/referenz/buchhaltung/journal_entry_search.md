---
description: "atrion API journal_entry_search (GET /journal_entries): Searches journal entries by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# journal_entry_search

`GET /api/atrion/v1/journal_entries`

Searches journal entries by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `journal_entry_search` |
| Right | account.group_account_invoice |
| Type | reading |
| Operation | `journal_entry.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the invoice or journal entry. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |
| `mandate` | query |  | Only the books of the mandate with this id. |

**Filters:** `filter[number]`, `filter[kind]`, `filter[state]`, `filter[payment_state]`, `filter[partner]`, `filter[date]`, `filter[invoice_date]`, `filter[date_due]`, `filter[reference]`, `filter[amount_total]`, `filter[amount_open]`, `filter[opening_balances]`, `filter[reversal_of]`. Operators as `filter[field][operator]`, several values separated by commas.
