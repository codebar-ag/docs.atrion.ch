---
description: "atrion API ai_model_search (GET /ai_models): Cerca i modelli di IA per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_model_search

`GET /api/atrion/v1/ai_models`

Cerca i modelli di IA per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `ai_model_search` |
| Diritto | atrion Administrator |
| Tipo | lettura |
| Operazione | `ai_model.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome del modello di IA. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[provider]`, `filter[name]`, `filter[listed]`, `filter[withdrawn]`, `filter[category]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
