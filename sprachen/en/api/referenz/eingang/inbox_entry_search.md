---
description: "atrion API inbox_entry_search (GET /inbox_entries): Searches inbox entries by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_search

`GET /api/atrion/v1/inbox_entries`

Searches inbox entries by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `inbox_entry_search` |
| Right | atrion_inbox.group_inbox |
| Type | reading |
| Operation | `inbox_entry.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name, the original file name, the subject, the sender and the text of the file. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[name]`, `filter[state]`, `filter[status]`, `filter[source]`, `filter[sender_email]`, `filter[document_type]`, `filter[mandate]`, `filter[property]`, `filter[party]`, `filter[date]`, `filter[filing]`, `filter[corrected]`, `filter[received_at][<]`, `filter[received_at][<=]`, `filter[received_at][>]`, `filter[received_at][>=]`, `filter[active]`. Operators as `filter[field][operator]`, several values separated by commas.
