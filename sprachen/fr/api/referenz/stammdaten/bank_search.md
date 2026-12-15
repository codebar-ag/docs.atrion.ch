---
description: "atrion API bank_search (GET /banks): Recherche les banques du répertoire des banques par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# bank_search

`GET /api/atrion/v1/banks`

Recherche les banques du répertoire des banques par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `bank_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `bank.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom de la banque dans le répertoire des banques. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |

**Filtres :** `filter[iid]`, `filter[name]`, `filter[bic]`, `filter[type]`, `filter[qr_iid]`, `filter[zip]`, `filter[city]`, `filter[country]`, `filter[merged]`, `filter[active]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
