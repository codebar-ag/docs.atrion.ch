---
description: "atrion API address_search (GET /addresses): Searches addresses by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# address_search

`GET /api/atrion/v1/addresses`

Searches addresses by filter, free text and sort. Returns one page and a cursor for the next.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `address_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `address.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the address. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filtri:** `filter[contact]`, `filter[type]`, `filter[street]`, `filter[zip]`, `filter[city]`, `filter[canton]`, `filter[country]`, `filter[date_start]`, `filter[date_end]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
