---
description: "atrion API team_attach (POST /teams/{id}/attach): Attaches a team to a mandate or to a management unit: its members see the mandate, or every mandate of the …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# team_attach

`POST /api/atrion/v1/teams/{id}/attach`

Attaches a team to a mandate or to a management unit: its members see the mandate, or every mandate of the unit. Attached already: nothing changes.

| Property | Value |
|---|---|
| MCP tool | `team_attach` |
| Right | atrion User |
| Type | writing |
| Operation | `team.attach` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `management_unit` | Value: id or code |  | The management unit, with all its mandates: id or code. Give this or mandate; only atrion Administrator. |
| `mandate` | Value: id or code |  | The mandate: its id. Give this or management_unit. |
