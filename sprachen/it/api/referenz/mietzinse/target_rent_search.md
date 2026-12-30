---
description: "atrion API target_rent_search (GET /target_rents): Cerca le pigioni teoriche per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_search

`GET /api/atrion/v1/target_rents`

Cerca le pigioni teoriche per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `target_rent_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `target_rent.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome della pigione teorica. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |
| `at` | query |  | Data di riferimento: solo le pigioni teoriche valide in quel giorno, per es. il 1° aprile. |

**Filtri:** `filter[unit]`, `filter[property]`, `filter[mandate]`, `filter[date_start][<=]`, `filter[date_start][>=]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[net]`, `filter[gross]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
