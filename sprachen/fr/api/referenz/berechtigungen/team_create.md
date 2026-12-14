---
description: "atrion API team_create (POST /teams): Creates a team."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_create

`POST /api/atrion/v1/teams`

Creates a team. With dry_run it only checks and returns all errors.

| Propriété | Valeur |
|---|---|
| Outil MCP | `team_create` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `team.create` version 1 |

## Paramètres

| Nom | Emplacement | Obligatoire | Description |
|---|---|---|---|
| `Idempotency-Key` | en-tête |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | en-tête |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | requête |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Entrée

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `code` | string |  | Fixed short key of the team, e.g. its number in Rimo (``verwgebiet``). |
| `name` | string | oui | Name |
| `sequence` | integer |  | Sequence |
| `responsible_user` | Valeur : id ou code |  | Responsible |
| `clerk_user` | Valeur : id ou code |  | Clerk |
| `members` | Liste de Valeur : id ou code |  | Members |
| `management_units` | Liste de Valeur : id ou code |  | The management units the team works for. |
| `phone` | string |  | Phone |
| `email` | string |  | E-mail |
