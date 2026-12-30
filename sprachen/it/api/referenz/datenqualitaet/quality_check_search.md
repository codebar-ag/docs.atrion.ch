---
description: "atrion API quality_check_search (GET /quality_checks): Cerca i controlli dei dati per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_check_search

`GET /api/atrion/v1/quality_checks`

Cerca i controlli dei dati per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `quality_check_search` |
| Diritto | atrion Administrator |
| Tipo | lettura |
| Operazione | `quality_check.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome del controllo dei dati. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[code]`, `filter[category]`, `filter[source]`, `filter[enabled]`, `filter[interval]`, `filter[last_run_at][is_null]`, `filter[last_run_at][<]`, `filter[last_run_at][>=]`, `filter[last_error][is_null]`, `filter[run_requested]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
