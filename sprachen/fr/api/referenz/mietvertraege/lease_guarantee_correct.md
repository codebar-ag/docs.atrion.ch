---
description: "atrion API lease_guarantee_correct (POST /lease_guarantees/{id}/correct): Corrige le montant, les dates, le motif de fin ou la note d'un cautionnement mal …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_guarantee_correct

`POST /api/atrion/v1/lease_guarantees/{id}/correct`

Corrige le montant, les dates, le motif de fin ou la note d'un cautionnement mal saisi, avec une note obligatoire. Pour une autre caution, terminer celui-ci et en créer un nouveau.

| Propriété | Valeur |
|---|---|
| Outil MCP | `lease_guarantee_correct` |
| Droit | atrion User |
| Type | écriture |
| Opération | `lease_guarantee.correct` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, et pour un essai, la requête s'exécute à nouveau. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `amount` | number |  | Montant corrigé en CHF ; 0 si aucun montant n'est convenu. |
| `correction_note` | string | oui | Pourquoi la correction est faite. |
| `date_end` | date ou null |  | Dernier jour corrigé ; null le rouvre. |
| `date_start` | date |  | Premier jour corrigé. |
| `end_reason` | Valeur : id ou code (`agreed`, `lease_ended`, `replaced`, `released`, `death`, `other`) ou null |  | Motif de fin corrigé. |
| `note` | string ou null |  | Remarque corrigée ; null la supprime. |
