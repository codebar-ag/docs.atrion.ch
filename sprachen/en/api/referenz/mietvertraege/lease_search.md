---
description: "atrion API lease_search (GET /leases): Searches leases by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_search

`GET /api/atrion/v1/leases`

Searches leases by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `lease_search` |
| Right | atrion User |
| Type | reading |
| Operation | `lease.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the number, the previous tenant number and the tenants. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |
| `at` | query |  | Key date: only the leases that run on that day, e.g. on 31 December; drafts never run. |

**Filters:** `filter[number]`, `filter[previous_tenant_number]`, `filter[unit]`, `filter[property]`, `filter[mandate]`, `filter[main_lease]`, `filter[type]`, `filter[party]`, `filter[date_start]`, `filter[date_fixed_end][is_null]`, `filter[date_fixed_end][<=]`, `filter[date_fixed_end][>=]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[handed_over]`, `filter[index_clause]`, `filter[option_kind]`, `filter[option_date][is_null]`, `filter[option_date][<=]`, `filter[option_date][>=]`, `filter[option_until][is_null]`, `filter[option_until][<=]`, `filter[option_until][>=]`, `filter[family_home]`, `filter[state]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`, `filter[joint_liability]`, `filter[several_liable]`, `filter[vat_option]`, `filter[vat_option_start]`, `filter[vat_option_end]`. Operators as `filter[field][operator]`, several values separated by commas.
