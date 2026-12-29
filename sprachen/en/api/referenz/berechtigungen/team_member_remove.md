---
description: "atrion API team_member_remove (POST /team_members/{id}/remove): Takes a person out of a team: the access to the mandates of the team ends at once, unless …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_member_remove

`POST /api/atrion/v1/team_members/{id}/remove`

Takes a person out of a team: the access to the mandates of the team ends at once, unless another team gives it. The membership stays in the history. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `team_member_remove` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `team_member.remove` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
