---
description: "atrion API property_search (GET /properties): Cerca gli immobili per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_search

`GET /api/atrion/v1/properties`

Cerca gli immobili per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `property_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `property.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome dell'immobile. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[mandate]`, `filter[number]`, `filter[name]`, `filter[street]`, `filter[zip]`, `filter[city]`, `filter[municipality]`, `filter[canton]`, `filter[type]`, `filter[ownership_form]`, `filter[egrid]`, `filter[state]`, `filter[active]`, `filter[analytic_account]`, `filter[date_start]`, `filter[date_end]`, `filter[vat_option]`, `filter[vat_option_start]`, `filter[vat_option_end]`, `filter[vat_option_art22]`, `filter[vat_option_full]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
