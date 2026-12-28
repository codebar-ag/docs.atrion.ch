---
description: "atrion API team_restore (POST /teams/{id}/restore): Brings an archived team back: its members see the mandates it is attached to again."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_restore

`POST /api/atrion/v1/teams/{id}/restore`

Brings an archived team back: its members see the mandates it is attached to again. Active already: nothing changes. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `team_restore` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `team.restore` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
