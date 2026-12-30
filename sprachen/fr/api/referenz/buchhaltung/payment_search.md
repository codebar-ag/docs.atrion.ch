---
description: "atrion API payment_search (GET /payments): Recherche les paiements par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# payment_search

`GET /api/atrion/v1/payments`

Recherche les paiements par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `payment_search` |
| Droit | account.group_account_invoice |
| Type | lecture |
| Opération | `payment.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom du paiement. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |
| `mandate` | requête |  | Uniquement la comptabilité du mandat ayant cet id. |

**Filtres :** `filter[number]`, `filter[direction]`, `filter[state]`, `filter[date]`, `filter[partner]`, `filter[amount]`, `filter[memo][ilike]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
