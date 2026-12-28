---
description: "atrion API lease_guarantee_end (POST /lease_guarantees/{id}/end): Ends a guarantee on a day."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_guarantee_end

`POST /api/atrion/v1/lease_guarantees/{id}/end`

Ends a guarantee on a day. It stays in the history of the lease.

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
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error the request runs again. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date_end` | date | yes | Last day of the guarantee. |
