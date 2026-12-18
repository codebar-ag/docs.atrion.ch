---
description: "atrion API unit_search (GET /units): Searches units by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_search

`GET /api/atrion/v1/units`

Searches units by filter, free text and sort. Returns one page and a cursor for the next.

| Propriété | Valeur |
|---|---|
| Outil MCP | `unit_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `unit.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Free text, searched in the name of the unit. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |
| `at` | requête |  | Key date: only units that exist on that day, e.g. the units on 31 December. |

**Filtres :** `filter[property]`, `filter[mandate]`, `filter[building]`, `filter[number]`, `filter[full_number]`, `filter[name]`, `filter[type]`, `filter[usage]`, `filter[floor]`, `filter[rooms]`, `filter[area_m2]`, `filter[ewid]`, `filter[oto_id]`, `filter[vacancy_reason]`, `filter[occupancy_state]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
