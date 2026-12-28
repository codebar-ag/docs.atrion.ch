---
description: "atrion API lease_take_over_unit (POST /leases/{id}/take_over_unit): Copies name, ancillary rooms, shared use and note of the unit into an active lease …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_take_over_unit

`POST /api/atrion/v1/leases/{id}/take_over_unit`

Copies name, ancillary rooms, shared use and note of the unit into an active lease again, e.g. after a wrong cellar number was corrected at the unit. The activation copies them once.

| Property | Value |
|---|---|
| MCP tool | `lease_take_over_unit` |
| Right | atrion User |
| Type | writing |
| Operation | `lease.take_over_unit` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
