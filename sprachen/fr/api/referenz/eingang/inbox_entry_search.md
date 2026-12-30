---
description: "atrion API inbox_entry_search (GET /inbox_entries): Recherche les entrées de l'application Entrée par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_entry_search

`GET /api/atrion/v1/inbox_entries`

Recherche les entrées de l'application Entrée par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `inbox_entry_search` |
| Droit | atrion_inbox.group_inbox |
| Type | lecture |
| Opération | `inbox_entry.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom, le nom de fichier d'origine, l'objet, l'expéditeur et le texte du fichier. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |

**Filtres :** `filter[name]`, `filter[state]`, `filter[status]`, `filter[source]`, `filter[sender_email]`, `filter[document_type]`, `filter[mandate]`, `filter[property]`, `filter[party]`, `filter[date]`, `filter[filing]`, `filter[corrected]`, `filter[received_at][<]`, `filter[received_at][<=]`, `filter[received_at][>]`, `filter[received_at][>=]`, `filter[active]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
