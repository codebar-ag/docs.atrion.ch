---
description: "atrion API team_update (PATCH /teams/{id}): Changes fields of a team."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_update

`PATCH /api/atrion/v1/teams/{id}`

Changes fields of a team. Fields left out stay as they are.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `team_update` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `team.update` Version 1 |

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
| `code` | string |  | Fixed short key of the team, e.g. its number in Rimo (``verwgebiet``). |
| `name` | string |  | Name |
| `sequence` | integer |  | Sequence |
| `responsible_user` | Wert: Id oder Code |  | Responsible |
| `clerk_user` | Wert: Id oder Code |  | Clerk |
| `members` | Liste von Wert: Id oder Code |  | Members |
| `management_units` | Liste von Wert: Id oder Code |  | The management units the team works for. |
| `phone` | string |  | Phone |
| `email` | string |  | E-mail |
