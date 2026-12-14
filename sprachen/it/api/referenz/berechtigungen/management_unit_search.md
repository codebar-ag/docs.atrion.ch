---
description: "atrion API management_unit_search (GET /management_units): Searches management units by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# management_unit_search

`GET /api/atrion/v1/management_units`

Searches management units by filter, free text and sort. Returns one page and a cursor for the next.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `management_unit_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `management_unit.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the management unit. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filtri:** `filter[code]`, `filter[name]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
