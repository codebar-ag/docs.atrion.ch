---
description: "atrion API document_template_search (GET /document_templates): Recherche les modèles de documents par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_search

`GET /api/atrion/v1/document_templates`

Recherche les modèles de documents par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `document_template_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `document_template.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom du modèle de document. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |
| `released` | requête |  | True : seulement les modèles à partir desquels des documents peuvent être créés. |

**Filtres :** `filter[name]`, `filter[document_type]`, `filter[layout]`, `filter[model]`, `filter[state]`, `filter[active]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
