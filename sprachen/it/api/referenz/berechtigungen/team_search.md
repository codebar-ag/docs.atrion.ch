---
description: "atrion API team_search (GET /teams): Searches teams by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_search

`GET /api/atrion/v1/teams`

Searches teams by filter, free text and sort. Returns one page and a cursor for the next.

| Proprietà | Valore |
|---|---|
| Strumento MCP | `team_search` |
| Diritto | atrion User |
| Tipo | lettura |
| Operazione | `team.search` versione 1 |

## Parametri

| Nome | Posizione | Obbligatorio | Descrizione |
|---|---|---|---|
| `text` | query |  | Free text, searched in the name of the team. |
| `sort` | query |  | Field to sort by; a leading minus sorts descending. |
| `limit` | query |  | Entries per page, at most 200. |
| `cursor` | query |  | next_cursor of the previous page, to get the next one. |

**Filtri:** `filter[code]`, `filter[name]`, `filter[active]`, `filter[responsible_user]`, `filter[clerk_user]`. Operatori nella forma `filter[campo][operatore]`, più valori separati da virgole.
