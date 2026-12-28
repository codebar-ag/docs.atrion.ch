---
description: "atrion API team_member_create (POST /team_members): Creates a team member."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_member_create

`POST /api/atrion/v1/team_members`

Creates a team member. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `team_member_create` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `team_member.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `role` | Value: id or code | yes | Role in this team: id or code of master_team_role. |
| `team` | Value: id or code | yes | The team: its id. |
| `user` | Value: id or code | yes | The person: id of atrion_user. One membership per person and team. |
