---
description: "atrion API lease_search (GET /leases): Recherche les baux par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_search

`GET /api/atrion/v1/leases`

Recherche les baux par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `lease.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le numéro, l'ancien numéro de locataire et les locataires. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |
| `at` | requête |  | Date de référence : seulement les baux en cours ce jour-là, p. ex. au 31 décembre ; les brouillons ne le sont jamais. |

**Filtres :** `filter[number]`, `filter[previous_tenant_number]`, `filter[unit]`, `filter[property]`, `filter[mandate]`, `filter[main_lease]`, `filter[type]`, `filter[party]`, `filter[date_start]`, `filter[date_fixed_end][is_null]`, `filter[date_fixed_end][<=]`, `filter[date_fixed_end][>=]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[handed_over]`, `filter[index_clause]`, `filter[option_kind]`, `filter[option_date][is_null]`, `filter[option_date][<=]`, `filter[option_date][>=]`, `filter[option_until][is_null]`, `filter[option_until][<=]`, `filter[option_until][>=]`, `filter[family_home]`, `filter[state]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`, `filter[joint_liability]`, `filter[several_liable]`, `filter[vat_option]`, `filter[vat_option_start]`, `filter[vat_option_end]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
