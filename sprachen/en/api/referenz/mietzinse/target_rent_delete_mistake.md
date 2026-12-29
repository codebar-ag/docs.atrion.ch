---
description: "atrion API target_rent_delete_mistake (POST /target_rents/{id}/delete_mistake): Deletes a target rent captured by mistake, for good: nothing refers to a …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_delete_mistake

`POST /api/atrion/v1/target_rents/{id}/delete_mistake`

Deletes a target rent captured by mistake, for good: nothing refers to a target rent. What was true once is archived or ended instead. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `target_rent_delete_mistake` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `target_rent.delete_mistake` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |
