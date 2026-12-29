---
description: "atrion API rent_delete_mistake (POST /rents/{id}/delete_mistake): Deletes a rent captured by mistake, for good: the rent before it holds on; the first rent …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_delete_mistake

`POST /api/atrion/v1/rents/{id}/delete_mistake`

Deletes a rent captured by mistake, for good: the rent before it holds on; the first rent only while it is the only one of a lease in draft. What was true once is archived or ended instead. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `rent_delete_mistake` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `rent.delete_mistake` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |
