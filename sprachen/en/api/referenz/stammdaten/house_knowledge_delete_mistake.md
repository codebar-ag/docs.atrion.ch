---
description: "atrion API house_knowledge_delete_mistake (POST /house_knowledge/{id}/delete_mistake): Deletes a text of the house knowledge captured by mistake, for good: …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# house_knowledge_delete_mistake

`POST /api/atrion/v1/house_knowledge/{id}/delete_mistake`

Deletes a text of the house knowledge captured by mistake, for good: nothing refers to it; answers given before keep their short quote. What was true once is archived or ended instead. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `house_knowledge_delete_mistake` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `house_knowledge.delete_mistake` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |
