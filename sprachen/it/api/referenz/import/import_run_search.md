---
description: "atrion API import_run_search (GET /import_runs): Cerca le esecuzioni di importazione per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_search

`GET /api/atrion/v1/import_runs`

Cerca le esecuzioni di importazione per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `import_run_search` |
| Diritto | atrion Administrator |
| Tipo | lettura |
| Operazione | `import_run.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome dell'importazione. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[source]`, `filter[state]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
