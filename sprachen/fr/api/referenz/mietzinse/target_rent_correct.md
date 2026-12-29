---
description: "atrion API target_rent_correct (POST /target_rents/{id}/correct): Corrige les dates ou les montants d'un loyer théorique mal saisi, avec une note obligatoire."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_correct

`POST /api/atrion/v1/target_rents/{id}/correct`

Corrige les dates ou les montants d'un loyer théorique mal saisi, avec une note obligatoire. Pour un nouveau loyer dès un jour donné, utiliser target_rent.create.

| Propriété | Valeur |
|---|---|
| Outil MCP | `target_rent_correct` |
| Droit | atrion User |
| Type | écriture |
| Opération | `target_rent.correct` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `components` | Liste de object |  | La liste complète des composantes, chacune une fois. |
| `correction_note` | string | oui | Pourquoi la correction est faite. |
| `date_end` | date ou null |  | Dernier jour corrigé ; null le rouvre. |
| `date_start` | date |  | Premier jour corrigé. |
| `note` | string ou null |  | Remarque corrigée ; null la supprime. |
