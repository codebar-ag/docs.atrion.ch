---
description: "atrion API setting_search (GET /settings): Cerca le impostazioni per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# setting_search

`GET /api/atrion/v1/settings`

Cerca le impostazioni per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `setting_search` |
| Diritto | atrion Administrator |
| Tipo | lettura |
| Operazione | `setting.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome dell'impostazione. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[key]`, `filter[name]`, `filter[type]`, `filter[per_mandate]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
