---
description: "atrion API ownership_search (GET /ownerships): Searches ownerships by filter, free text and sort."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ownership_search

`GET /api/atrion/v1/ownerships`

Searches ownerships by filter, free text and sort. Returns one page and a cursor for the next.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ownership_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `ownership.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Free text, searched in the name of the ownership. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |
| `at` | requête |  | Key date: only ownership on that day, e.g. who owned the property on 1 January. |

**Filtres :** `filter[property]`, `filter[mandate]`, `filter[party]`, `filter[share]`, `filter[date_start]`, `filter[date_end]`, `filter[is_lessor]`, `filter[end_reason]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
