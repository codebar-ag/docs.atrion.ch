---
description: "atrion API master_team_role_create (POST /master_team_roles): Creates a role in a team."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# master_team_role_create

`POST /api/atrion/v1/master_team_roles`

Creates a role in a team. With dry_run it only checks and returns all errors.

| Property | Value |
|---|---|
| MCP tool | `master_team_role_create` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `master_team_role.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `code` | string | yes | Fixed technical key; REST, MCP and the importer refer to the value by it. |
| `import_internal_key` | string |  | Key of the record inside the legacy system, e.g. its database id or UUID. |
| `import_reference` | string |  | Number users saw in the legacy system. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Legacy system this record was imported from. |
| `is_clerk` | boolean |  | People with this role do the daily work: to-dos of the mandates go to them first. |
| `is_responsible` | boolean |  | People with this role answer for the mandates of the team: asked to activate, reminded first. |
| `name` | string | yes | Name |
| `sequence` | integer |  | Sequence |
