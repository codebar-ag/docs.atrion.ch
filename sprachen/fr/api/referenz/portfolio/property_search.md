---
description: "atrion API property_search (GET /properties): Recherche les immeubles par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_search

`GET /api/atrion/v1/properties`

Recherche les immeubles par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `property_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `property.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom de l'immeuble. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |

**Filtres :** `filter[mandate]`, `filter[number]`, `filter[name]`, `filter[street]`, `filter[zip]`, `filter[city]`, `filter[municipality]`, `filter[canton]`, `filter[type]`, `filter[ownership_form]`, `filter[egrid]`, `filter[state]`, `filter[active]`, `filter[analytic_account]`, `filter[date_start]`, `filter[date_end]`, `filter[vat_option]`, `filter[vat_option_start]`, `filter[vat_option_end]`, `filter[vat_option_art22]`, `filter[vat_option_full]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
