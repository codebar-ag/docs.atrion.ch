---
description: "atrion API ai_provider_search (GET /ai_providers): Cerca i provider di IA per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_search

`GET /api/atrion/v1/ai_providers`

Cerca i provider di IA per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `ai_provider_search` |
| Diritto | atrion Administrator |
| Tipo | lettura |
| Operazione | `ai_provider.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome del provider di IA. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[name]`, `filter[kind]`, `filter[personal_data_allowed]`, `filter[status]`, `filter[key_set]`, `filter[active]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
