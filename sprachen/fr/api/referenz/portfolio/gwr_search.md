---
description: "atrion API gwr_search (POST /op/gwr.search): Recherche dans le Registre fédéral des bâtiments et des logements (RegBL) par EGID ou par rue, numéro et NPA, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# gwr_search

`POST /api/atrion/v1/op/gwr.search`

Recherche dans le Registre fédéral des bâtiments et des logements (RegBL) par EGID ou par rue, numéro et NPA, aussi pour un bâtiment qu'atrion n'a pas encore ; ne modifie rien. Pour un bâtiment d'atrion, utiliser building.gwr_lookup et unit.gwr_suggest.

| Propriété | Valeur |
|---|---|
| Outil MCP | `gwr_search` |
| Droit | atrion User |
| Type | lecture |
| Opération | `gwr.search` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `egid` | integer |  | EGID ; l'adresse n'est alors pas prise en compte. |
| `house_number` | string |  | Numéro de maison. |
| `street` | string |  | Rue sans le numéro. |
| `zip` | string |  | NPA. |
