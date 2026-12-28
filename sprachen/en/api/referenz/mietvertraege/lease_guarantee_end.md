---
description: "atrion API lease_guarantee_end (POST /lease_guarantees/{id}/end): Ends a guarantee on a day with a reason."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_guarantee_end

`POST /api/atrion/v1/lease_guarantees/{id}/end`

Ends a guarantee on a day with a reason. It stays in the history of the lease.

| Property | Value |
|---|---|
| MCP tool | `lease_guarantee_end` |
| Right | atrion User |
| Type | writing |
| Operation | `lease_guarantee.end` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date_end` | date | yes | Last day of the guarantee. |
| `end_reason` | Value: id or code (`agreed`, `lease_ended`, `replaced`, `released`, `death`, `other`) | yes | Why it ends: id or code, e.g. released or lease_ended. |
