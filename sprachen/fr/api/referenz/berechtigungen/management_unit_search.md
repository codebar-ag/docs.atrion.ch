---
description: "atrion API management_unit_search (GET /management_units): Searches management units by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# management_unit_search

`GET /api/atrion/v1/management_units`

Searches management units by filter, free text and sort. Returns one page and a cursor for the next.

| Propriété | Valeur |
|---|---|
| Outil MCP | `management_unit_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `management_unit.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Free text, searched in the name of the management unit. |
| `sort` | requête |  | Field to sort by; a leading minus sorts descending. |
| `limit` | requête |  | Entries per page, at most 200. |
| `cursor` | requête |  | next_cursor of the previous page, to get the next one. |

**Filtres :** `filter[code]`, `filter[name]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
