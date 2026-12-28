---
description: "atrion API unit_gwr_suggest (POST /buildings/{id}/gwr_suggest): Propose l'EWID des objets d'un bâtiment dont le type a un EWID et qui n'en ont pas encore : …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_gwr_suggest

`POST /api/atrion/v1/buildings/{id}/gwr_suggest`

Propose l'EWID des objets d'un bâtiment dont le type a un EWID et qui n'en ont pas encore : les logements du RegBL pour l'EGID du bâtiment sont comparés à chaque objet selon l'étage, les pièces, la surface (±5 %) et le numéro de logement. Une paire qui est la seule meilleure pour les deux avec un score d'au moins 0.9 est reprise avec apply (avec les numéros de logement vides) ; les autres attendent sur la liste de contrôle des identifiants manquants. Si le RegBL ne peut pas être interrogé, rien n'est modifié.

| Propriété | Valeur |
|---|---|
| Outil MCP | `unit_gwr_suggest` |
| Droit | atrion User |
| Type | écriture |
| Opération | `unit.gwr_suggest` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `apply` | boolean |  | Reprendre chaque EWID qui correspond clairement. |
