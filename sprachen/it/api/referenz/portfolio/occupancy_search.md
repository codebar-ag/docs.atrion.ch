---
description: "atrion API occupancy_search (GET /occupancies): Cerca le occupazioni per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# occupancy_search

`GET /api/atrion/v1/occupancies`

Cerca le occupazioni per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `occupancy_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `occupancy.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome dell'occupazione. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |
| `at` | query |  | Data di riferimento: solo le occupazioni di quel giorno, p. es. gli sfitti al 31 dicembre. |

**Filtri:** `filter[unit]`, `filter[property]`, `filter[mandate]`, `filter[kind]`, `filter[date_start][<=]`, `filter[date_start][>=]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[vacancy_reason]`, `filter[counts_vacant]`, `filter[origin]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`, `filter[lease]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
