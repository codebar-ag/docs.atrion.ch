---
description: "atrion API atrion_user_update (PATCH /atrion_users/{id}): Changes fields of a user."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# atrion_user_update

`PATCH /api/atrion/v1/atrion_users/{id}`

Changes fields of a user. Fields left out stay as they are.

| Propriété | Valeur |
|---|---|
| Outil MCP | `atrion_user_update` |
| Droit | atrion Administrator |
| Type | écriture |
| Opération | `atrion_user.update` version 1 |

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
| `management_units` | Liste de Valeur : id ou code |  | An atrion User sees the mandates of these management units only. |
| `teams` | Liste de Valeur : id ou code |  | The teams the user is a member of. |
