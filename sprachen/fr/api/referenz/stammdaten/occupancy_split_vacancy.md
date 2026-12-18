---
description: "atrion API occupancy_split_vacancy (POST /units/{id}/split_vacancy): Changes the vacancy of a unit from a day: the vacancy of that day ends the day before …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# occupancy_split_vacancy

`POST /api/atrion/v1/units/{id}/split_vacancy`

Changes the vacancy of a unit from a day: the vacancy of that day ends the day before and a new one with the new reason starts. Only vacancies; «let» comes from a lease, never by hand.

| Propriété | Valeur |
|---|---|
| Outil MCP | `occupancy_split_vacancy` |
| Droit | atrion User |
| Type | écriture |
| Opération | `occupancy.split_vacancy` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `available_from` | date |  | From when the unit can be let. |
| `date_start` | date | oui | First day of the new vacancy; may lie in the future. |
| `note` | string |  | Note on the new vacancy. |
| `planned_end` | date |  | The new vacancy is planned until then, e.g. renovation until 30 June. |
| `vacancy_reason` | Valeur : id ou code (`first_letting`, `renovation`, `vacant`, `not_lettable`, `own_use`) | oui | Reason of the new vacancy: id or code, e.g. renovation. |
