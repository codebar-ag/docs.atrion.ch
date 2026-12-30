---
description: "atrion API house_knowledge_archive (POST /house_knowledge/{id}/archive): Archives a text of the house knowledge."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# house_knowledge_archive

`POST /api/atrion/v1/house_knowledge/{id}/archive`

Archives a text of the house knowledge. It stays stored and can be restored in atrion; nothing is deleted.

| Property | Value |
|---|---|
| MCP tool | `house_knowledge_archive` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `house_knowledge.archive` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
