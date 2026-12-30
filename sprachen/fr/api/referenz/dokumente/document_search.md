---
description: "atrion API document_search (GET /documents): Recherche les documents par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_search

`GET /api/atrion/v1/documents`

Recherche les documents par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `document.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom, le texte du fichier, la référence, le type, l'expéditeur et les enregistrements. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |
| `record` | requête |  | Seulement les documents de cet enregistrement et de ce qui en dépend, p. ex. d'un immeuble avec ses objets. |

**Filtres :** `filter[reference]`, `filter[name]`, `filter[type]`, `filter[origin]`, `filter[signed]`, `filter[date]`, `filter[valid_until][is_null]`, `filter[valid_until][<]`, `filter[valid_until][<=]`, `filter[valid_until][>]`, `filter[valid_until][>=]`, `filter[sender]`, `filter[retain_until][is_null]`, `filter[retain_until][<]`, `filter[retain_until][>=]`, `filter[active]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
