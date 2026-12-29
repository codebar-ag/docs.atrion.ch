---
description: "atrion API membership_correct (POST /memberships/{id}/correct): Corrige après coup les dates, la part ou le rôle d'une affiliation, avec une note obligatoire."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_correct

`POST /api/atrion/v1/memberships/{id}/correct`

Corrige après coup les dates, la part ou le rôle d'une affiliation, avec une note obligatoire.

| Propriété | Valeur |
|---|---|
| Outil MCP | `membership_correct` |
| Droit | atrion User |
| Type | écriture |
| Opération | `membership.correct` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même entrée dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre entrée donne 409. Sont enregistrées les réponses réussies et les entrées qui enfreignent le schéma ; après toute autre erreur, pour un essai à blanc et pour ce qui ne fait que lire, la requête est exécutée à nouveau. 404 si vous n'avez plus le droit de voir l'enregistrement de la réponse enregistrée. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `correction_note` | string | oui | Pourquoi les données sont corrigées. |
| `date_end` | date ou null |  | Fin corrigée ; null la rend de nouveau actuelle. |
| `date_start` | date ou null |  | Début corrigé ; null : personne ne sait depuis quand. |
| `end_reason` | Valeur : id ou code (`sale`, `death`, `divorce`, `left`, `other`) ou null |  | Motif de fin corrigé. |
| `role` | Valeur : id ou code (`owner`, `co_owner`, `spouse`, `partner`, `heir`, `flatmate`, `business_partner`, `member`) |  | Rôle corrigé : id ou code de atrion.master.membership.role. |
| `share` | object ou null |  | Part corrigée sous forme de fraction ; null la supprime. |
