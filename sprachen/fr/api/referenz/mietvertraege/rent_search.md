---
description: "atrion API rent_search (GET /rents): Recherche les loyers par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_search

`GET /api/atrion/v1/rents`

Recherche les loyers par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `rent_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `rent.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom du loyer. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |
| `at` | requête |  | Date de référence : seulement les loyers valables ce jour-là, p. ex. au 1er avril. |

**Filtres :** `filter[lease]`, `filter[unit]`, `filter[property]`, `filter[mandate]`, `filter[date_start]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[state]`, `filter[reason]`, `filter[is_step]`, `filter[is_contested]`, `filter[is_proposal]`, `filter[net]`, `filter[gross]`, `filter[active]`, `filter[reference_rate]`, `filter[index_month]`, `filter[cost_date]`, `filter[reference_rate_possible]`, `filter[has_reservation]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
