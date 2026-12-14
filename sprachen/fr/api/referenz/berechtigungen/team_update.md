---
description: "atrion API team_update (PATCH /teams/{id}): Changes fields of a team."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_update

`PATCH /api/atrion/v1/teams/{id}`

Changes fields of a team. Fields left out stay as they are.

| Propriété | Valeur |
|---|---|
| Outil MCP | `team_update` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `team.update` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `id` | chemin | oui | Id of the record. |
| `Idempotency-Key` | en-tête |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | en-tête |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | requête |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `code` | string |  | Fixed short key of the team, e.g. its number in Rimo (``verwgebiet``). |
| `name` | string |  | Name |
| `sequence` | integer |  | Sequence |
| `responsible_user` | Valeur : id ou code |  | Responsible |
| `clerk_user` | Valeur : id ou code |  | Clerk |
| `members` | Liste de Valeur : id ou code |  | Members |
| `management_units` | Liste de Valeur : id ou code |  | The management units the team works for. |
| `phone` | string |  | Phone |
| `email` | string |  | E-mail |
