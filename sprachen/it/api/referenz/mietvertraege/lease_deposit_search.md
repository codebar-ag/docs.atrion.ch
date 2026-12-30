---
description: "atrion API lease_deposit_search (GET /lease_deposits): Cerca le garanzie locative per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_search

`GET /api/atrion/v1/lease_deposits`

Cerca le garanzie locative per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `lease_deposit_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `lease_deposit.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome della garanzia locativa. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[lease]`, `filter[property]`, `filter[mandate]`, `filter[type]`, `filter[amount_agreed]`, `filter[date_paid][is_null]`, `filter[date_paid][<=]`, `filter[date_paid][>=]`, `filter[institution]`, `filter[date_released][is_null]`, `filter[date_released][<=]`, `filter[date_released][>=]`, `filter[state]`, `filter[outstanding]`, `filter[to_release]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
