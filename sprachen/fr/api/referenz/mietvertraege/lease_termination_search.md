---
description: "atrion API lease_termination_search (GET /lease_terminations): Recherche les résiliations de baux par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_termination_search

`GET /api/atrion/v1/lease_terminations`

Recherche les résiliations de baux par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_termination_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `lease_termination.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom de la résiliation d'un bail. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |

**Filtres :** `filter[lease]`, `filter[terminated_by]`, `filter[kind]`, `filter[reason]`, `filter[date_received][is_null]`, `filter[date_received][<=]`, `filter[date_received][>=]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[date_returned][is_null]`, `filter[date_returned][<=]`, `filter[date_returned][>=]`, `filter[date_withdrawn][is_null]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
