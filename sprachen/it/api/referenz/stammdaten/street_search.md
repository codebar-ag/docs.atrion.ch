---
description: "atrion API street_search (GET /streets): Cerca vie per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# street_search

`GET /api/atrion/v1/streets`

Cerca vie per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `street_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `street.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome della via della Posta. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[zip]`, `filter[name]`, `filter[kind]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
