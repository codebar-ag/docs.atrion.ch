---
description: "atrion API municipality_search (GET /municipalities): Cerca i comuni per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# municipality_search

`GET /api/atrion/v1/municipalities`

Cerca i comuni per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `municipality_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `municipality.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome del comune. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[bfs_number]`, `filter[name]`, `filter[district]`, `filter[canton]`, `filter[active]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
