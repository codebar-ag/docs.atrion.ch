---
description: "atrion API lease_deposit_search (GET /lease_deposits): Searches lease deposits by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_search

`GET /api/atrion/v1/lease_deposits`

Searches lease deposits by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `lease_deposit_search` |
| Right | atrion User |
| Type | reading |
| Operation | `lease_deposit.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the lease deposit. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[lease]`, `filter[property]`, `filter[mandate]`, `filter[type]`, `filter[amount_agreed]`, `filter[date_paid][is_null]`, `filter[date_paid][<=]`, `filter[date_paid][>=]`, `filter[institution]`, `filter[date_released][is_null]`, `filter[date_released][<=]`, `filter[date_released][>=]`, `filter[state]`, `filter[outstanding]`, `filter[to_release]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operators as `filter[field][operator]`, several values separated by commas.
