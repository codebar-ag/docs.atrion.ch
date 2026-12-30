---
description: "atrion API quality_check_search (GET /quality_checks): Recherche les contrôles des données par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_check_search

`GET /api/atrion/v1/quality_checks`

Recherche les contrôles des données par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `quality_check_search` |
| Droit | atrion Administrator |
| Type | lecture |
| Opération | `quality_check.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom du contrôle des données. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |

**Filtres :** `filter[code]`, `filter[category]`, `filter[source]`, `filter[enabled]`, `filter[interval]`, `filter[last_run_at][is_null]`, `filter[last_run_at][<]`, `filter[last_run_at][>=]`, `filter[last_error][is_null]`, `filter[run_requested]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
