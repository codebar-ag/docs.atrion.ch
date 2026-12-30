---
description: "atrion API ai_usage_search (GET /ai_usages): Cerca le voci del consumo di token per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_usage_search

`GET /api/atrion/v1/ai_usages`

Cerca le voci del consumo di token per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `ai_usage_search` |
| Diritto | atrion Administrator |
| Tipo | lettura |
| Operazione | `ai_usage.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome della voce del consumo di token. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[called_at][>=]`, `filter[called_at][<]`, `filter[use]`, `filter[kind]`, `filter[provider]`, `filter[model]`, `filter[day][>=]`, `filter[day][<]`, `filter[cost_state]`, `filter[user]`, `filter[client]`, `filter[source]`, `filter[status]`, `filter[record_model]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
