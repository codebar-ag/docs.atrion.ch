---
description: "atrion API relation_correct (POST /relations/{id}/correct): Corrige après coup le type ou les dates d'une relation, avec une note obligatoire."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# relation_correct

`POST /api/atrion/v1/relations/{id}/correct`

Corrige après coup le type ou les dates d'une relation, avec une note obligatoire.

| Propriété | Valeur |
|---|---|
| Outil MCP | `relation_correct` |
| Droit | atrion User |
| Type | écriture |
| Opération | `relation.correct` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `correction_note` | string | oui | Pourquoi les données sont corrigées. |
| `date_end` | date ou null |  | Fin corrigée ; null la fait courir à nouveau. |
| `date_start` | date |  | Début corrigé. |
| `end_reason` | Valeur : id ou code (`lifted`, `revoked`, `death`, `separation`, `other`) ou null |  | Motif de fin corrigé. |
| `relation_type` | Valeur : id ou code (`deputy`, `guardian`, `parents`, `attorney`, `executor`, `spouse`, `registered_partner`, `life_partner`) |  | Type corrigé : id ou code de atrion.master.relation.type. |
