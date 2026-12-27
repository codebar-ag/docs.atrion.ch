---
description: "atrion API ai_provider_search (GET /ai_providers): Recherche les fournisseurs d'IA par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_provider_search

`GET /api/atrion/v1/ai_providers`

Recherche les fournisseurs d'IA par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ai_provider_search` |
| Droit | atrion Administrator |
| Type | lecture |
| Opération | `ai_provider.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom du fournisseur d'IA. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |

**Filtres :** `filter[name]`, `filter[kind]`, `filter[personal_data_allowed]`, `filter[status]`, `filter[key_set]`, `filter[active]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
