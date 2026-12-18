---
description: "atrion API ownership_correct (POST /ownerships/{id}/correct): Corrige la part, les dates, le bailleur ou le motif de fin d'une propriété saisie par erreur, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ownership_correct

`POST /api/atrion/v1/ownerships/{id}/correct`

Corrige la part, les dates, le bailleur ou le motif de fin d'une propriété saisie par erreur, avec une note obligatoire. Les règles de chaque jour restent valables. Uniquement atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `ownership_correct` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `ownership.correct` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `correction_note` | string | oui | Pourquoi la correction est faite. |
| `date_end` | date ou null |  | Fin corrigée ; null la rend de nouveau actuelle. |
| `date_start` | date |  | Début corrigé. |
| `end_reason` | Valeur : id ou code (`sale`, `death`, `divorce`, `left`, `other`) ou null |  | Motif de fin corrigé. |
| `is_lessor` | boolean |  | Bailleur corrigé. |
| `share` | number |  | Part corrigée. |
