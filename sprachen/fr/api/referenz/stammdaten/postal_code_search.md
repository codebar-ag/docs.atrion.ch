---
description: "atrion API postal_code_search (GET /postal_codes): Recherche les numéros postaux par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# postal_code_search

`GET /api/atrion/v1/postal_codes`

Recherche les numéros postaux par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `postal_code_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `postal_code.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom du numéro postal. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |

**Filtres :** `filter[zip]`, `filter[additional_number]`, `filter[name]`, `filter[source]`, `filter[zip_type]`, `filter[canton]`, `filter[country]`, `filter[municipality]`, `filter[language]`, `filter[active]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
