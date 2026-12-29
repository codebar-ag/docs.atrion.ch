---
description: "atrion API lease_delete_mistake (POST /leases/{id}/delete_mistake): Deletes a lease captured by mistake, for good: only a draft no other lease is linked to, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_delete_mistake

`POST /api/atrion/v1/leases/{id}/delete_mistake`

Deletes a lease captured by mistake, for good: only a draft no other lease is linked to, with its tenant, rents, deposit and guarantees. What was true once is archived or ended instead. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `lease_delete_mistake` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `lease.delete_mistake` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |
