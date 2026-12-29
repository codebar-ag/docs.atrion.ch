---
description: "atrion API document_add_signed (POST /documents/{id}/add_signed): Adds the scan of the signed document to a generated document, with the same reference."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_add_signed

`POST /api/atrion/v1/documents/{id}/add_signed`

Adds the scan of the signed document to a generated document, with the same reference. It becomes the current version; the generated file stays (document.download with original).

| Property | Value |
|---|---|
| MCP tool | `document_add_signed` |
| Right | atrion User |
| Type | writing |
| Operation | `document.add_signed` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `content` | string | yes | The scan in base64: a PDF or a picture. |
| `name` | string | yes | File name of the scan with its extension. |
