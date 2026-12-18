---
description: "atrion API master_unit_usage_search (GET /master_unit_usages): Searches master unit usages by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_unit_usage_search

`GET /api/atrion/v1/master_unit_usages`

Searches master unit usages by filter, free text and sort. Returns one page and a cursor for the next.

| Proprietà | Valore |
|---|---|
| Strumento MCP | solo REST |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `master_unit_usage.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the unit usage. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[code]`, `filter[name]`, `filter[active]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
