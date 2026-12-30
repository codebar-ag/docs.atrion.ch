---
description: "atrion API master_team_role_search (GET /master_team_roles): Recherche les rôles dans une équipe par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_team_role_search

`GET /api/atrion/v1/master_team_roles`

Recherche les rôles dans une équipe par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `master_team_role_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `master_team_role.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom du rôle dans une équipe. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |

**Filtres :** `filter[code]`, `filter[name]`, `filter[active]`, `filter[is_responsible]`, `filter[is_clerk]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
