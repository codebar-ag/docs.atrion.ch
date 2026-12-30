---
description: "atrion API relation_search (GET /relations): Recherche les relations par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# relation_search

`GET /api/atrion/v1/relations`

Recherche les relations par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `relation_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `relation.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom de la relation. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |
| `at` | requête |  | Date de référence : uniquement les relations en cours ce jour-là. |
| `contact` | requête |  | Uniquement les relations de ce contact, dans les deux sens (représenté ou représentant). |

**Filtres :** `filter[contact]`, `filter[related_contact]`, `filter[relation_type]`, `filter[category]`, `filter[date_start][<=]`, `filter[date_start][>=]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[end_reason]`, `filter[correspondence_to]`, `filter[scope]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
