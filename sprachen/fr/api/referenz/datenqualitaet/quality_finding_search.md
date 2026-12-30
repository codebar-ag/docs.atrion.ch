---
description: "atrion API quality_finding_search (GET /quality_findings): Recherche les constats par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_finding_search

`GET /api/atrion/v1/quality_findings`

Recherche les constats par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `quality_finding_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `quality_finding.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le nom du constat d'un contrôle des données. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |
| `record` | requête |  | Uniquement les constats de cet enregistrement : l'id d'un contact, mandat, immeuble, bâtiment, objet ou bail. |

**Filtres :** `filter[check]`, `filter[category]`, `filter[problem]`, `filter[state]`, `filter[next_step]`, `filter[mandate]`, `filter[first_found_at][<]`, `filter[first_found_at][>=]`, `filter[last_found_at][<]`, `filter[last_found_at][>=]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
