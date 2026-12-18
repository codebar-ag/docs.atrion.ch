---
description: "atrion API occupancy_search (GET /occupancies): Searches occupancies by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# occupancy_search

`GET /api/atrion/v1/occupancies`

Searches occupancies by filter, free text and sort. Returns one page and a cursor for the next.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `occupancy_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `occupancy.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the occupancy. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |
| `at` | query |  | Key date: only occupancies on that day, e.g. the vacancies on 31 December. |

**Filtri:** `filter[unit]`, `filter[property]`, `filter[mandate]`, `filter[kind]`, `filter[date_start]`, `filter[date_end]`, `filter[vacancy_reason]`, `filter[counts_vacant]`, `filter[origin]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
