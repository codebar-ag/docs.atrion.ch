---
description: "atrion API postal_code_search (GET /postal_codes): Cerca i numeri postali per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# postal_code_search

`GET /api/atrion/v1/postal_codes`

Cerca i numeri postali per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `postal_code_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `postal_code.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome del numero postale. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[zip]`, `filter[additional_number]`, `filter[name]`, `filter[source]`, `filter[zip_type]`, `filter[canton]`, `filter[country]`, `filter[municipality]`, `filter[language]`, `filter[active]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
