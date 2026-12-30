---
description: "atrion API rent_search (GET /rents): Cerca le pigioni per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_search

`GET /api/atrion/v1/rents`

Cerca le pigioni per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `rent_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `rent.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome della pigione. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |
| `at` | query |  | Giorno di riferimento: solo le pigioni valide in quel giorno, per es. il 1° aprile. |

**Filtri:** `filter[lease]`, `filter[unit]`, `filter[property]`, `filter[mandate]`, `filter[date_start]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[state]`, `filter[reason]`, `filter[is_step]`, `filter[is_contested]`, `filter[is_proposal]`, `filter[net]`, `filter[gross]`, `filter[active]`, `filter[reference_rate]`, `filter[index_month]`, `filter[cost_date]`, `filter[reference_rate_possible]`, `filter[has_reservation]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
