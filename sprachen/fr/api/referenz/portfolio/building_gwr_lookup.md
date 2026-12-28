---
description: "atrion API building_gwr_lookup (POST /buildings/{id}/gwr_lookup): Recherche un bâtiment dans le registre fédéral des bâtiments et des logements (RegBL) : …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# building_gwr_lookup

`POST /api/atrion/v1/buildings/{id}/gwr_lookup`

Recherche un bâtiment dans le registre fédéral des bâtiments et des logements (RegBL) : par son EGID s'il est défini, sinon par rue, numéro et NPA. Avec apply, un bâtiment trouvé (ou l'egid choisi) fournit EGID, année de construction et étages ; sinon le résultat attend sur la liste de contrôle des identifiants manquants. Si le RegBL ne peut pas être interrogé, rien n'est modifié.

| Propriété | Valeur |
|---|---|
| Outil MCP | `building_gwr_lookup` |
| Droit | atrion User |
| Type | écriture |
| Opération | `building.gwr_lookup` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `apply` | boolean |  | Reprendre EGID, année de construction et étages lorsqu'exactement un bâtiment est trouvé ou qu'egid est indiqué. |
| `egid` | integer |  | Rechercher cet EGID au lieu de l'EGID ou de l'adresse du bâtiment, p. ex. l'un de plusieurs trouvés. |
