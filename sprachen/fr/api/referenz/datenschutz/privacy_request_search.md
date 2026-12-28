---
description: "atrion API privacy_request_search (GET /privacy_requests): Recherche les demandes de protection des données par filtre, texte libre et tri."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_search

`GET /api/atrion/v1/privacy_requests`

Recherche les demandes de protection des données par filtre, texte libre et tri. Renvoie une page et un curseur pour la suivante.

| Propriété | Valeur |
|---|---|
| Outil MCP | `privacy_request_search` |
| Droit | atrion_privacy.group_person_export |
| Type | lecture |
| Opération | `privacy_request.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `text` | requête |  | Texte libre, recherché dans le numéro et le nom de la personne. |
| `sort` | requête |  | Champ de tri ; un signe moins en tête trie par ordre décroissant. |
| `limit` | requête |  | Entrées par page, 200 au maximum. |
| `cursor` | requête |  | next_cursor de la page précédente, pour obtenir la suivante. |

**Filtres :** `filter[number]`, `filter[kind]`, `filter[contact]`, `filter[date_received]`, `filter[date_due]`, `filter[responsible]`, `filter[state]`, `filter[active]`, `filter[import_source]`, `filter[import_internal_key]`, `filter[import_reference]`. Opérateurs sous la forme `filter[champ][opérateur]`, plusieurs valeurs séparées par des virgules.
