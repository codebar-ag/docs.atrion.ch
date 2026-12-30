---
description: "atrion API quality_finding_search (GET /quality_findings): Searches quality findings by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_finding_search

`GET /api/atrion/v1/quality_findings`

Searches quality findings by filter, free text and sort. Returns one page and a cursor for the next.

| Property | Value |
|---|---|
| MCP tool | `quality_finding_search` |
| Right | atrion User |
| Type | reading |
| Operation | `quality_finding.search` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the finding of a data check. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |
| `record` | query |  | Only findings of this record: the id of a contact, mandate, property, building, unit or lease. |

**Filters:** `filter[check]`, `filter[category]`, `filter[problem]`, `filter[state]`, `filter[next_step]`, `filter[mandate]`, `filter[first_found_at][<]`, `filter[first_found_at][>=]`, `filter[last_found_at][<]`, `filter[last_found_at][>=]`. Operators as `filter[field][operator]`, several values separated by commas.
