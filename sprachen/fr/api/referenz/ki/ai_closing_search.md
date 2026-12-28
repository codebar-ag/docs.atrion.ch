---
description: "atrion API ai_closing_search (GET /ai_closings): Recherche les justificatifs mensuels de l'utilisation de l'IA par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ai_closing_search

`GET /api/atrion/v1/ai_closings`

Recherche les justificatifs mensuels de l'utilisation de l'IA par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ai_closing_search` |
| Droit | atrion Administrator |
| Type | lecture |
| Opération | `ai_closing.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom du justificatif mensuel de l'utilisation de l'IA. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |

**Filtres :** `filter[month]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
