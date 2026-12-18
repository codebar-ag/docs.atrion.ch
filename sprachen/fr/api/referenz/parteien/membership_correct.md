---
description: "atrion API membership_correct (POST /memberships/{id}/correct): Corrige après coup les dates, la part ou le rôle d'une affiliation, avec une note obligatoire."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# membership_correct

`POST /api/atrion/v1/memberships/{id}/correct`

Corrige après coup les dates, la part ou le rôle d'une affiliation, avec une note obligatoire. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `membership_correct` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `membership.correct` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `correction_note` | string | oui | Pourquoi les données sont corrigées. |
| `date_end` | date ou null |  | Fin corrigée ; null la rend de nouveau actuelle. |
| `date_start` | date |  | Début corrigé. |
| `end_reason` | Valeur : id ou code (`sale`, `death`, `divorce`, `left`, `other`) ou null |  | Motif de fin corrigé. |
| `role` | Valeur : id ou code (`owner`, `co_owner`, `spouse`, `partner`, `heir`, `flatmate`, `business_partner`, `member`) |  | Rôle corrigé : id ou code de atrion.master.membership.role. |
| `share` | number ou null |  | Part corrigée. |
