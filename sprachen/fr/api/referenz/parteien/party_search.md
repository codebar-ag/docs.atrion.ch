---
description: "atrion API party_search (GET /parties): Recherche les parties par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# party_search

`GET /api/atrion/v1/parties`

Recherche les parties par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `party_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `party.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom de la partie. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |

**Filtres :** `filter[number]`, `filter[name]`, `filter[type]`, `filter[community_type]`, `filter[notification_channel]`, `filter[email][ilike]`, `filter[active]`, `filter[street][ilike]`, `filter[zip]`, `filter[city]`, `filter[canton]`, `filter[municipality]`, `filter[country]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
