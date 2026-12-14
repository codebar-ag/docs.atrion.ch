---
description: "atrion API master_industry_search (GET /master_industries): Searches master industries by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_industry_search

`GET /api/atrion/v1/master_industries`

Searches master industries by filter, free text and sort. Returns one page and a cursor for the next.

| Propriété | Valeur |
|---|---|
| Outil MCP | `master_industry_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `master_industry.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Free text, searched in the name of the industry or occupation. |
| `sort` | requête |  | Field to sort by; a leading minus sorts descending. |
| `limit` | requête |  | Entries per page, at most 200. |
| `cursor` | requête |  | next_cursor of the previous page, to get the next one. |

**Filtres :** `filter[code]`, `filter[name]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
