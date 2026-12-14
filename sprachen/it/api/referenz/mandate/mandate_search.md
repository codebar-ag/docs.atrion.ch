---
description: "atrion API mandate_search (GET /mandates): Searches mandates by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_search

`GET /api/atrion/v1/mandates`

Searches mandates by filter, free text and sort. Returns one page and a cursor for the next.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `mandate_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `mandate.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the mandate. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filtri:** `filter[number]`, `filter[name]`, `filter[type]`, `filter[state]`, `filter[active]`, `filter[date_start]`, `filter[date_end]`, `filter[termination_date]`, `filter[termination_reason]`, `filter[management_unit]`, `filter[management_scope]`, `filter[vat_option]`, `filter[zip]`, `filter[city]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`, `filter[team]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
