---
description: "atrion API document_read_again (POST /documents/{id}/read_again): Reads the text of a document anew, within minutes in the background, e.g. after the AI …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_read_again

`POST /api/atrion/v1/documents/{id}/read_again`

Reads the text of a document anew, within minutes in the background, e.g. after the AI provider for scans was down or the recognition of scans was switched on. Until then the present text stays. Refused for files whose text atrion does not read itself, such as those of Word or Excel.

| Property | Value |
|---|---|
| MCP tool | `document_read_again` |
| Right | atrion User |
| Type | writing |
| Operation | `document.read_again` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
