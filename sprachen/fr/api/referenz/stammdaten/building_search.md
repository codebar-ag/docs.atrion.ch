---
description: "atrion API building_search (GET /buildings): Searches buildings by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# building_search

`GET /api/atrion/v1/buildings`

Searches buildings by filter, free text and sort. Returns one page and a cursor for the next.

| Propriété | Valeur |
|---|---|
| Outil MCP | `building_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `building.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Free text, searched in the name of the building. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |

**Filtres :** `filter[property]`, `filter[mandate]`, `filter[name]`, `filter[street]`, `filter[zip]`, `filter[city]`, `filter[municipality]`, `filter[canton]`, `filter[egid]`, `filter[group]`, `filter[year_built]`, `filter[year_renovated]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
