---
description: "atrion API contact_search (GET /contacts): Cerca i contatti per filtro, testo libero e ordinamento."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_search

`GET /api/atrion/v1/contacts`

Cerca i contatti per filtro, testo libero e ordinamento. Restituisce una pagina e un cursore per la successiva.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `contact_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `contact.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Testo libero, cercato nel nome del contatto. |
| `sort` | query |  | Campo di ordinamento; un segno meno iniziale ordina in modo decrescente. |
| `limit` | query |  | Voci per pagina, al massimo 200. |
| `cursor` | query |  | next_cursor della pagina precedente, per ottenere la successiva. |

**Filtri:** `filter[number]`, `filter[name]`, `filter[is_company]`, `filter[company]`, `filter[search_key]`, `filter[first_name][ilike]`, `filter[last_name]`, `filter[industry]`, `filter[gender]`, `filter[date_of_birth]`, `filter[date_of_death][is_null]`, `filter[nationality]`, `filter[legal_form]`, `filter[business_uid]`, `filter[vat_number]`, `filter[lang]`, `filter[notification_channel]`, `filter[tags][in]`, `filter[email]`, `filter[phone]`, `filter[active]`, `filter[street][ilike]`, `filter[zip]`, `filter[city]`, `filter[canton]`, `filter[municipality]`, `filter[country]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`, `filter[anonymised_on][is_null]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
