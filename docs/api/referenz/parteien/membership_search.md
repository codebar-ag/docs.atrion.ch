---
description: "atrion API membership_search (GET /memberships): Searches memberships by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_search

`GET /api/atrion/v1/memberships`

Searches memberships by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `membership_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `membership.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the membership. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |
| `at` | Abfrage |  | Key date: only memberships active on that day, e.g. who was a member on 1 March 2027. |

**Filter:** `filter[party]`, `filter[contact]`, `filter[role]`, `filter[date_start]`, `filter[date_end]`, `filter[end_reason]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
