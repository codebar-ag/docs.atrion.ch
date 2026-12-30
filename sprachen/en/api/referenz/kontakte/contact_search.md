---
description: "atrion API contact_search (GET /contacts): Searches contacts by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_search

`GET /api/atrion/v1/contacts`

Searches contacts by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `contact_search` |
| Right | atrion User |
| Type | reading |
| Operation | `contact.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the contact. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filters:** `filter[number]`, `filter[name]`, `filter[is_company]`, `filter[company]`, `filter[search_key]`, `filter[first_name][ilike]`, `filter[last_name]`, `filter[industry]`, `filter[gender]`, `filter[date_of_birth]`, `filter[date_of_death][is_null]`, `filter[nationality]`, `filter[legal_form]`, `filter[business_uid]`, `filter[vat_number]`, `filter[lang]`, `filter[notification_channel]`, `filter[tags][in]`, `filter[email]`, `filter[phone]`, `filter[active]`, `filter[street][ilike]`, `filter[zip]`, `filter[city]`, `filter[canton]`, `filter[municipality]`, `filter[country]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`, `filter[anonymised_on][is_null]`. Operators as `filter[field][operator]`, several values separated by commas.
