---
description: "atrion API unit_archive (POST /units/{id}/archive): Closes a unit from a day with a reason and archives it: its occupancy ends the day before and its status …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_archive

`POST /api/atrion/v1/units/{id}/archive`

Closes a unit from a day with a reason and archives it: its occupancy ends the day before and its status is closed. Nothing is deleted. Only atrion Administrator.

| Propriété | Valeur |
|---|---|
| Outil MCP | `unit_archive` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `unit.archive` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id de l'enregistrement. |
| `Idempotency-Key` | en-tête |  | La même clé avec la même saisie dans les 24 heures renvoie la réponse enregistrée avec Idempotent-Replayed: true ; une autre saisie donne 409. |
| `atrion-Import-Run` | en-tête |  | Id d'une exécution d'import en cours (import_run.start) de cet utilisateur : l'écriture appartient à l'exécution (audit, import_run.revert). Pour l'importateur atrion. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `date` | date |  | First day the unit no longer exists, today or earlier; default today. Its occupancy ends the day before. |
| `reason` | string | oui | Why, e.g. merged with 12/102. |
