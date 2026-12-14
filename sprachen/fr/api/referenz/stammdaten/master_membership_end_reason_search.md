---
description: "atrion API master_membership_end_reason_search (GET /master_membership_end_reasons): Searches master membership end reasons by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_membership_end_reason_search

`GET /api/atrion/v1/master_membership_end_reasons`

Searches master membership end reasons by filter, free text and sort. Returns one page and a cursor for the next.

| Propriété | Valeur |
|---|---|
| Outil MCP | REST uniquement |
| Droit | atrion User |
| Type | lecture |
| Opération | `master_membership_end_reason.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Free text, searched in the name of the membership end reason. |
| `sort` | requête |  | Field to sort by; a leading minus sorts descending. |
| `limit` | requête |  | Entries per page, at most 200. |
| `cursor` | requête |  | next_cursor of the previous page, to get the next one. |

**Filtres :** `filter[code]`, `filter[name]`, `filter[active]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
