---
description: "atrion API relation_end (POST /relations/{id}/end): Ends a relation on a date with a reason."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# relation_end

`POST /api/atrion/v1/relations/{id}/end`

Ends a relation on a date with a reason. The relation stays in the history.

| Property | Value |
|---|---|
| MCP tool | `relation_end` |
| Right | atrion User |
| Type | writing |
| Operation | `relation.end` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date_end` | date | yes | Last day of the relation. |
| `end_reason` | Value: id or code (`lifted`, `revoked`, `death`, `separation`, `other`) | yes | Why it ends: id or code of atrion.master.relation.end.reason. |
