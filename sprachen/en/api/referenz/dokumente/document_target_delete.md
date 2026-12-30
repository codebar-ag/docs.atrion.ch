---
description: "atrion API document_target_delete (POST /document_targets/{id}/delete): Deletes a required document from the list, for good; documents that are there stay."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_target_delete

`POST /api/atrion/v1/document_targets/{id}/delete`

Deletes a required document from the list, for good; documents that are there stay. To pause it, archive it instead. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `document_target_delete` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `document_target.delete` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |
