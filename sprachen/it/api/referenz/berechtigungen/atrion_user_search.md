---
description: "atrion API atrion_user_search (GET /atrion_users): Searches atrion users by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# atrion_user_search

`GET /api/atrion/v1/atrion_users`

Searches atrion users by filter, free text and sort. Returns one page and a cursor for the next.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `atrion_user_search` |
| Diritto | atrion Administrator |
| Tipo | lettura |
| Operazione | `atrion_user.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the user. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filtri:** `filter[name]`, `filter[login]`, `filter[active]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
