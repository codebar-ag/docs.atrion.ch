---
description: "atrion API address_search (GET /addresses): Recherche les adresses par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# address_search

`GET /api/atrion/v1/addresses`

Recherche les adresses par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `address_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `address.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom de l'adresse. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |

**Filtres :** `filter[contact]`, `filter[type]`, `filter[street][ilike]`, `filter[zip]`, `filter[city]`, `filter[canton]`, `filter[municipality]`, `filter[country]`, `filter[date_start][<=]`, `filter[date_start][>=]`, `filter[date_start][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[date_end][is_null]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
