---
description: "atrion API atrion_user_update (PATCH /atrion_users/{id}): Changes fields of a user."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# atrion_user_update

`PATCH /api/atrion/v1/atrion_users/{id}`

Changes fields of a user. Fields left out stay as they are.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `atrion_user_update` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `atrion_user.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id of the record. |
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | Abfrage |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `management_units` | Liste von Wert: Id oder Code |  | An atrion User sees the mandates of these management units only. |
| `teams` | Liste von Wert: Id oder Code |  | The teams the user is a member of. |
