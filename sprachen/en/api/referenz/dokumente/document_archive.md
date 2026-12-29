---
description: "atrion API document_archive (POST /documents/{id}/archive): Archives a document."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_archive

`POST /api/atrion/v1/documents/{id}/archive`

Archives a document. It stays stored and can be restored in atrion; nothing is deleted.

| Property | Value |
|---|---|
| MCP tool | `document_archive` |
| Right | atrion User |
| Type | writing |
| Operation | `document.archive` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
