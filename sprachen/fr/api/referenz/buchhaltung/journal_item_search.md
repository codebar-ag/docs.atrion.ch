---
description: "atrion API journal_item_search (GET /journal_items): Recherche les lignes d'écriture par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# journal_item_search

`GET /api/atrion/v1/journal_items`

Recherche les lignes d'écriture par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `journal_item_search` |
| Droit | account.group_account_invoice |
| Type | lecture |
| Opération | `journal_item.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom de la ligne d'écriture. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |
| `mandate` | requête |  | Uniquement la comptabilité du mandat ayant cet id. |

**Filtres :** `filter[entry]`, `filter[state]`, `filter[date]`, `filter[label][ilike]`, `filter[account]`, `filter[partner]`, `filter[debit]`, `filter[credit]`, `filter[date_due]`, `filter[reconciled]`, `filter[property]`, `filter[lease]`, `filter[unit_ownership]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
