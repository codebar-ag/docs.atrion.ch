---
description: "atrion API lease_withdraw_termination (POST /leases/{id}/withdraw_termination): Withdraws the termination of a lease that still runs: the lease, its tenant …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_withdraw_termination

`POST /api/atrion/v1/leases/{id}/withdraw_termination`

Withdraws the termination of a lease that still runs: the lease, its tenant and the occupancy of the unit go on as before. Refused once the unit is let again. The withdrawn termination stays in the history.

| Property | Value |
|---|---|
| MCP tool | `lease_withdraw_termination` |
| Right | atrion User |
| Type | writing |
| Operation | `lease.withdraw_termination` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `linked_leases` | List of uuid |  | Linked leases whose termination is withdrawn too. |
| `reason` | string | yes | Why the termination is withdrawn. |
