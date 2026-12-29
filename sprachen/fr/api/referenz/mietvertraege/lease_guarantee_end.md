---
description: "atrion API lease_guarantee_end (POST /lease_guarantees/{id}/end): Met fin à un cautionnement à une date, avec un motif."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_guarantee_end

`POST /api/atrion/v1/lease_guarantees/{id}/end`

Met fin à un cautionnement à une date, avec un motif. Il reste dans l'historique du bail.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_guarantee_end` |
| Droit | atrion User |
| Type | écriture |
| Opération | `lease_guarantee.end` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date_end` | date | oui | Dernier jour du cautionnement. |
| `end_reason` | Valeur : id ou code (`agreed`, `lease_ended`, `replaced`, `released`, `death`, `other`) | oui | Pourquoi il prend fin : id ou code, p. ex. released ou lease_ended. |
