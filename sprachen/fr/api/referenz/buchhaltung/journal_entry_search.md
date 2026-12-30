---
description: "atrion API journal_entry_search (GET /journal_entries): Recherche les factures et écritures par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# journal_entry_search

`GET /api/atrion/v1/journal_entries`

Recherche les factures et écritures par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `journal_entry_search` |
| Droit | account.group_account_invoice |
| Type | lecture |
| Opération | `journal_entry.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom de la facture ou de l'écriture. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |
| `mandate` | requête |  | Uniquement la comptabilité du mandat ayant cet id. |

**Filtres :** `filter[number]`, `filter[kind]`, `filter[state]`, `filter[payment_state]`, `filter[partner]`, `filter[date]`, `filter[invoice_date]`, `filter[date_due]`, `filter[reference]`, `filter[amount_total]`, `filter[amount_open]`, `filter[opening_balances]`, `filter[reversal_of]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
