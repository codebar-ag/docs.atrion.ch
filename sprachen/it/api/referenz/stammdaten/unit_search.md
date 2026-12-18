---
description: "atrion API unit_search (GET /units): Searches units by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_search

`GET /api/atrion/v1/units`

Searches units by filter, free text and sort. Returns one page and a cursor for the next.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `unit_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `unit.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the unit. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |
| `at` | query |  | Key date: only units that exist on that day, e.g. the units on 31 December. |

**Filtri:** `filter[property]`, `filter[mandate]`, `filter[building]`, `filter[number]`, `filter[full_number]`, `filter[name]`, `filter[type]`, `filter[usage]`, `filter[floor]`, `filter[rooms]`, `filter[area_m2]`, `filter[ewid]`, `filter[oto_id]`, `filter[vacancy_reason]`, `filter[occupancy_state]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
