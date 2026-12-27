---
description: "atrion API inbox_rule_search (GET /inbox_rules): Searches inbox rules by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_rule_search

`GET /api/atrion/v1/inbox_rules`

Searches inbox rules by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `inbox_rule_search` |
| Right | atrion_inbox.group_inbox |
| Type | reading |
| Operation | `inbox_rule.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the inbox rule. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[document_type]`, `filter[filing]`. Operators as `filter[field][operator]`, several values separated by commas.
