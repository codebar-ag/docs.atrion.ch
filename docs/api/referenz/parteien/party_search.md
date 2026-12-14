---
description: "atrion API party_search (GET /parties): Searches parties by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# party_search

`GET /api/atrion/v1/parties`

Searches parties by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `party_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `party.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the party. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[number]`, `filter[name]`, `filter[type]`, `filter[subtype]`, `filter[notification_channel]`, `filter[email]`, `filter[active]`, `filter[street]`, `filter[zip]`, `filter[city]`, `filter[canton]`, `filter[country]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
