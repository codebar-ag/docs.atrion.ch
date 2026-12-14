---
description: "atrion API mandate_search (GET /mandates): Searches mandates by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_search

`GET /api/atrion/v1/mandates`

Searches mandates by filter, free text and sort. Returns one page and a cursor for the next.

| Propriété | Valeur |
|---|---|
| Outil MCP | `mandate_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `mandate.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Free text, searched in the name of the mandate. |
| `sort` | requête |  | Field to sort by; a leading minus sorts descending. |
| `limit` | requête |  | Entries per page, at most 200. |
| `cursor` | requête |  | next_cursor of the previous page, to get the next one. |

**Filtres :** `filter[number]`, `filter[name]`, `filter[type]`, `filter[state]`, `filter[active]`, `filter[date_start]`, `filter[date_end]`, `filter[termination_date]`, `filter[termination_reason]`, `filter[management_unit]`, `filter[management_scope]`, `filter[vat_option]`, `filter[zip]`, `filter[city]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`, `filter[team]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
