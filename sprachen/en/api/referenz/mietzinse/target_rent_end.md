---
description: "atrion API target_rent_end (POST /target_rents/{id}/end): Ends a target rent without a new one, e.g. when the unit is used by its owner."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_end

`POST /api/atrion/v1/target_rents/{id}/end`

Ends a target rent without a new one, e.g. when the unit is used by its owner. A new target rent ends the open one by itself (target_rent.create).

| Property | Value |
|---|---|
| MCP tool | `target_rent_end` |
| Right | atrion User |
| Type | writing |
| Operation | `target_rent.end` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date_end` | date | yes | Last day of the target rent. |
