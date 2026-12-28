---
description: "atrion API lease_activate (POST /leases/{id}/activate): Activates a lease in draft together with the linked leases still in draft, all or none."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_activate

`POST /api/atrion/v1/leases/{id}/activate`

Activates a lease in draft together with the linked leases still in draft, all or none. Returns everything that is missing at once. A lease that has already ended is recorded with lease.terminate instead.

| Property | Value |
|---|---|
| MCP tool | `lease_activate` |
| Right | atrion User |
| Type | writing |
| Operation | `lease.activate` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
