---
description: "atrion API team_search (GET /teams): Searches teams by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_search

`GET /api/atrion/v1/teams`

Searches teams by filter, free text and sort. Returns one page and a cursor for the next.

| Propriété | Valeur |
|---|---|
| Outil MCP | `team_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `team.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Free text, searched in the name of the team. |
| `sort` | requête |  | Field to sort by; a leading minus sorts descending. |
| `limit` | requête |  | Entries per page, at most 200. |
| `cursor` | requête |  | next_cursor of the previous page, to get the next one. |

**Filtres :** `filter[code]`, `filter[name]`, `filter[active]`, `filter[responsible_user]`, `filter[clerk_user]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
