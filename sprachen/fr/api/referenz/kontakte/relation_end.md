---
description: "atrion API relation_end (POST /relations/{id}/end): Met fin à une relation à une date, avec un motif."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# relation_end

`POST /api/atrion/v1/relations/{id}/end`

Met fin à une relation à une date, avec un motif. La relation reste dans l'historique.

| Propriété | Valeur |
|---|---|
| Outil MCP | `relation_end` |
| Droit | atrion User |
| Type | écriture |
| Opération | `relation.end` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, et pour un essai, la requête s'exécute à nouveau. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_end` | date | oui | Dernier jour de la relation. |
| `end_reason` | Valeur : id ou code (`lifted`, `revoked`, `death`, `separation`, `other`) | oui | Pourquoi elle prend fin : id ou code de atrion.master.relation.end.reason. |
