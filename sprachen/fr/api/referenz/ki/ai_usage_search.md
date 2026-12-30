---
description: "atrion API ai_usage_search (GET /ai_usages): Recherche les entrées de la consommation de jetons par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_usage_search

`GET /api/atrion/v1/ai_usages`

Recherche les entrées de la consommation de jetons par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ai_usage_search` |
| Droit | atrion Administrator |
| Type | lecture |
| Opération | `ai_usage.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom de l'entrée de la consommation de jetons. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |

**Filtres :** `filter[called_at][>=]`, `filter[called_at][<]`, `filter[use]`, `filter[kind]`, `filter[provider]`, `filter[model]`, `filter[day][>=]`, `filter[day][<]`, `filter[cost_state]`, `filter[user]`, `filter[client]`, `filter[source]`, `filter[status]`, `filter[record_model]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
