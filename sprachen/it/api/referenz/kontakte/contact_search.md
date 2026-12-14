---
description: "atrion API contact_search (GET /contacts): Searches contacts by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_search

`GET /api/atrion/v1/contacts`

Searches contacts by filter, free text and sort. Returns one page and a cursor for the next.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `contact_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `contact.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the contact. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filtri:** `filter[number]`, `filter[name]`, `filter[is_company]`, `filter[company]`, `filter[search_key]`, `filter[first_name]`, `filter[last_name]`, `filter[industry]`, `filter[gender]`, `filter[date_of_birth]`, `filter[date_of_death]`, `filter[nationality]`, `filter[legal_form]`, `filter[business_uid]`, `filter[vat_number]`, `filter[lang]`, `filter[notification_channel]`, `filter[tags]`, `filter[email]`, `filter[active]`, `filter[street]`, `filter[zip]`, `filter[city]`, `filter[canton]`, `filter[country]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
