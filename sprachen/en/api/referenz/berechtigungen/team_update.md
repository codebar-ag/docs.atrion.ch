---
description: "atrion API team_update (PATCH /teams/{id}): Changes fields of a team."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_update

`PATCH /api/atrion/v1/teams/{id}`

Changes fields of a team. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `team_update` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `team.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `clerk_user` | Value: id or code |  | Clerk |
| `code` | string |  | Fixed short key of the team, e.g. its number in Rimo (``verwgebiet``). |
| `email` | string |  | E-mail |
| `management_units` | List of Value: id or code |  | The management units the team works for. |
| `members` | List of Value: id or code |  | Members |
| `name` | string |  | Name |
| `phone` | string |  | Phone |
| `responsible_user` | Value: id or code |  | Responsible |
| `sequence` | integer |  | Sequence |
