---
description: "atrion API team_create (POST /teams): Creates a team."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_create

`POST /api/atrion/v1/teams`

Creates a team. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `team_create` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `team.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `clerk_user` | Value: id or code |  | Clerk |
| `code` | string |  | Fixed short key of the team, e.g. its number in Rimo (``verwgebiet``). |
| `email` | string |  | E-mail |
| `import_date` | date-time |  | Imported on |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `management_units` | List of Value: id or code |  | The management units the team works for. |
| `members` | List of Value: id or code |  | Members |
| `name` | string | yes | Name |
| `phone` | string |  | Phone |
| `responsible_user` | Value: id or code |  | Responsible |
| `sequence` | integer |  | Sequence |
