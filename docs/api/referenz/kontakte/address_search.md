---
description: "atrion API address_search (GET /addresses): Searches addresses by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# address_search

`GET /api/atrion/v1/addresses`

Searches addresses by filter, free text and sort. Returns one page and a cursor for the next.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `address_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `address.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `text` | Abfrage |  | Free text, searched in the name of the address. |
| `sort` | Abfrage |  | Field to sort by; a leading minus sorts descending. |
| `limit` | Abfrage |  | Entries per page, at most 200. |
| `cursor` | Abfrage |  | next_cursor of the previous page, to get the next one. |

**Filter:** `filter[contact]`, `filter[type]`, `filter[street]`, `filter[zip]`, `filter[city]`, `filter[canton]`, `filter[country]`, `filter[date_start]`, `filter[date_end]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatoren als `filter[feld][operator]`, mehrere Werte mit Komma.
