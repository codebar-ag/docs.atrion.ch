---
description: "atrion API team_create (POST /teams): Creates a team."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_create

`POST /api/atrion/v1/teams`

Creates a team. With dry_run it only checks and returns all errors.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `team_create` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `team.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | Abfrage |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `code` | string |  | Fixed short key of the team, e.g. its number in Rimo (``verwgebiet``). |
| `name` | string | ja | Name |
| `sequence` | integer |  | Sequence |
| `responsible_user` | Wert: Id oder Code |  | Responsible |
| `clerk_user` | Wert: Id oder Code |  | Clerk |
| `members` | Liste von Wert: Id oder Code |  | Members |
| `management_units` | Liste von Wert: Id oder Code |  | The management units the team works for. |
| `phone` | string |  | Phone |
| `email` | string |  | E-mail |
