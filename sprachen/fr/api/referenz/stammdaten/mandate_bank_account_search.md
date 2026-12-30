---
description: "atrion API mandate_bank_account_search (GET /mandate_bank_accounts): Recherche les comptes bancaires des mandats par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_bank_account_search

`GET /api/atrion/v1/mandate_bank_accounts`

Recherche les comptes bancaires des mandats par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `mandate_bank_account_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `mandate_bank_account.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom du compte bancaire d'un mandat. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |

**Filtres :** `filter[confirmed]`, `filter[date_end][is_null]`, `filter[date_end][<]`, `filter[date_end][>=]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
