---
description: "atrion API lease_form_duty_search (GET /lease_form_duties): Recherche les territoires où la formule de loyer initial est obligatoire par filtre, texte libre …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_form_duty_search

`GET /api/atrion/v1/lease_form_duties`

Recherche les territoires où la formule de loyer initial est obligatoire par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_form_duty_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `lease_form_duty.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom du territoire où la formule de loyer initial est obligatoire. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |

**Filtres :** `filter[code]`, `filter[name]`, `filter[canton]`, `filter[active]`, `filter[district_bfs]`, `filter[municipality_bfs]`, `filter[date_start][is_null]`, `filter[date_start][<=]`, `filter[date_start][>=]`, `filter[date_end][is_null]`, `filter[date_end][<=]`, `filter[date_end][>=]`, `filter[yearly]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
