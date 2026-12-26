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
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `code` | string |  | Fixed short key of the team, e.g. its number in Rimo (``verwgebiet``). |
| `name` | string |  | Name |
| `sequence` | integer |  | Sequence |
| `responsible_user` | Value: id or code |  | Responsible |
| `clerk_user` | Value: id or code |  | Clerk |
| `members` | List of Value: id or code |  | Members |
| `management_units` | List of Value: id or code |  | The management units the team works for. |
| `phone` | string |  | Phone |
| `email` | string |  | E-mail |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
