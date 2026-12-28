---
description: "atrion API lease_deadlines (POST /op/lease.deadlines): Lists the deadlines of the active leases: the day a lease was terminated to, the end of a fixed term …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deadlines

`POST /api/atrion/v1/op/lease.deadlines`

Lists the deadlines of the active leases: the day a lease was terminated to, the end of a fixed term and of a minimum term. At most 500, the next one first; total counts all.

| Property | Value |
|---|---|
| MCP tool | `lease_deadlines` |
| Right | atrion User |
| Type | reading |
| Operation | `lease.deadlines` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error the request runs again. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date_from` | date |  | Deadlines from this day on; default today. |
| `date_until` | date |  | Deadlines up to this day. |
| `kinds` | List of string: `terminated`, `fixed_end`, `min_end_tenant`, `min_end_landlord` |  | Only these kinds. |
| `mandate` | uuid |  | Only leases of this mandate. |
| `property` | uuid |  | Only leases of this property. |
