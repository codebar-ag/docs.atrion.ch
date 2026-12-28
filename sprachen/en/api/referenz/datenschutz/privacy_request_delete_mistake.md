---
description: "atrion API privacy_request_delete_mistake (POST /privacy_requests/{id}/delete_mistake): Deletes a privacy request captured by mistake, for good: only while …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_delete_mistake

`POST /api/atrion/v1/privacy_requests/{id}/delete_mistake`

Deletes a privacy request captured by mistake, for good: only while it was not answered. What was true once is archived or ended instead. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `privacy_request_delete_mistake` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `privacy_request.delete_mistake` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |
