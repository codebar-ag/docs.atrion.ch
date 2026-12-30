---
description: "atrion API mandate_search (GET /mandates): Recherche les mandats par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_search

`GET /api/atrion/v1/mandates`

Recherche les mandats par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `mandate_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `mandate.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom du mandat. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |

**Filtres :** `filter[number]`, `filter[name]`, `filter[type]`, `filter[state]`, `filter[active]`, `filter[date_start]`, `filter[date_end]`, `filter[termination_date][<=]`, `filter[termination_date][>=]`, `filter[termination_date][is_null]`, `filter[termination_reason]`, `filter[management_unit]`, `filter[teams]`, `filter[management_scope]`, `filter[vat_option]`, `filter[vat_liable]`, `filter[vat_liable_start][<=]`, `filter[vat_liable_start][>=]`, `filter[vat_liable_start][is_null]`, `filter[vat_period]`, `filter[zip]`, `filter[city]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
