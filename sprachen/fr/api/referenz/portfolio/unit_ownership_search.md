---
description: "atrion API unit_ownership_search (GET /unit_ownerships): Recherche les propriétaires des objets par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_ownership_search

`GET /api/atrion/v1/unit_ownerships`

Recherche les propriétaires des objets par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `unit_ownership_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `unit_ownership.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom du propriétaire d'un objet. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |
| `at` | requête |  | Date de référence : uniquement la propriété à ce jour, p. ex. à qui appartenait l'objet le 31 décembre. |

**Filtres :** `filter[unit]`, `filter[property]`, `filter[party]`, `filter[share_percent]`, `filter[date_start][<=]`, `filter[date_start][>=]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[owner_occupied]`, `filter[end_reason]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
