---
description: "atrion API document_template_delete_mistake (POST /document_templates/{id}/delete_mistake): Deletes a document template captured by mistake, for good: only …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_delete_mistake

`POST /api/atrion/v1/document_templates/{id}/delete_mistake`

Deletes a document template captured by mistake, for good: only while it was never released. What was true once is archived or ended instead. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `document_template_delete_mistake` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `document_template.delete_mistake` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |
