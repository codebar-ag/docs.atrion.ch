---
description: "atrion API document_type_search (GET /document_types): Cerca i tipi di documento per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_type_search

`GET /api/atrion/v1/document_types`

Cerca i tipi di documento per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `document_type_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `document_type.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome del tipo di documento. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[code]`, `filter[name]`, `filter[allow_mandate]`, `filter[allow_property]`, `filter[allow_building]`, `filter[allow_unit]`, `filter[allow_lease]`, `filter[allow_party]`, `filter[active]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
