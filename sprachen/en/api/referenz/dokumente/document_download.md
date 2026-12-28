---
description: "atrion API document_download (POST /documents/{id}/download): Returns the file of a document, the current version or the one atrion generated, in base64."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_download

`POST /api/atrion/v1/documents/{id}/download`

Returns the file of a document, the current version or the one atrion generated, in base64. It is the filed file, never a new one.

| Property | Value |
|---|---|
| MCP tool | `document_download` |
| Right | atrion User |
| Type | reading |
| Operation | `document.download` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `original` | boolean |  | True: the file as atrion generated it, also when a signed scan is the current version. |
