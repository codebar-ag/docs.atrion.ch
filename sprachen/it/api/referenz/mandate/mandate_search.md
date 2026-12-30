---
description: "atrion API mandate_search (GET /mandates): Cerca i mandati per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_search

`GET /api/atrion/v1/mandates`

Cerca i mandati per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `mandate_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `mandate.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome del mandato. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[number]`, `filter[name]`, `filter[type]`, `filter[state]`, `filter[active]`, `filter[date_start]`, `filter[date_end]`, `filter[termination_date][<=]`, `filter[termination_date][>=]`, `filter[termination_date][is_null]`, `filter[termination_reason]`, `filter[management_unit]`, `filter[teams]`, `filter[management_scope]`, `filter[vat_option]`, `filter[vat_liable]`, `filter[vat_liable_start][<=]`, `filter[vat_liable_start][>=]`, `filter[vat_liable_start][is_null]`, `filter[vat_period]`, `filter[zip]`, `filter[city]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
