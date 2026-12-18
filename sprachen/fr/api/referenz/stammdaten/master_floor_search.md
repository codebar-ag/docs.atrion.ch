---
description: "atrion API master_floor_search (GET /master_floors): Recherche les étages par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_floor_search

`GET /api/atrion/v1/master_floors`

Recherche les étages par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | REST uniquement |
| Droit | atrion User |
| Type | lecture |
| Opération | `master_floor.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom de l'étage. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |

**Filtres :** `filter[code]`, `filter[name]`, `filter[active]`, `filter[gwr_code]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
