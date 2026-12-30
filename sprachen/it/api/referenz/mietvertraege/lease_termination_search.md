---
description: "atrion API lease_termination_search (GET /lease_terminations): Cerca le disdette dei contratti per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_termination_search

`GET /api/atrion/v1/lease_terminations`

Cerca le disdette dei contratti per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_termination_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `lease_termination.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome della disdetta di un contratto. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[lease]`, `filter[terminated_by]`, `filter[kind]`, `filter[reason]`, `filter[date_received][is_null]`, `filter[date_received][<=]`, `filter[date_received][>=]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[date_returned][is_null]`, `filter[date_returned][<=]`, `filter[date_returned][>=]`, `filter[date_withdrawn][is_null]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
