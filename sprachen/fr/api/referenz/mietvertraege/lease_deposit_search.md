---
description: "atrion API lease_deposit_search (GET /lease_deposits): Recherche les garanties de loyer par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_search

`GET /api/atrion/v1/lease_deposits`

Recherche les garanties de loyer par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_deposit_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `lease_deposit.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom de la garantie de loyer. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |

**Filtres :** `filter[lease]`, `filter[property]`, `filter[mandate]`, `filter[type]`, `filter[amount_agreed]`, `filter[date_paid][is_null]`, `filter[date_paid][<=]`, `filter[date_paid][>=]`, `filter[institution]`, `filter[date_released][is_null]`, `filter[date_released][<=]`, `filter[date_released][>=]`, `filter[state]`, `filter[outstanding]`, `filter[to_release]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
