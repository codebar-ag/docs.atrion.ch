---
description: "atrion API occupancy_correct (POST /occupancies/{id}/correct): Corrects reason, start, planned end or available from of a vacancy captured wrongly, with a …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# occupancy_correct

`POST /api/atrion/v1/occupancies/{id}/correct`

Corrects reason, start, planned end or available from of a vacancy captured wrongly, with a required note for its history. The occupancies stay without gaps.

| Propriété | Valeur |
|---|---|
| Outil MCP | `occupancy_correct` |
| Droit | atrion User |
| Type | écriture |
| Opération | `occupancy.correct` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `available_from` | date ou null |  | Corrected available from; null removes it. |
| `correction_note` | string | oui | Why the occupancy is corrected. |
| `date_start` | date |  | Corrected first day; the previous occupancy ends the day before. |
| `planned_end` | date ou null |  | Corrected planned end; null removes it. |
| `vacancy_reason` | Valeur : id ou code (`first_letting`, `renovation`, `vacant`, `not_lettable`, `own_use`) |  | Corrected reason: id or code. |
