---
description: "atrion API document_text (POST /documents/{id}/text): Reads the text of a document, e.g. of a PDF, in parts of 8000 characters."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_text

`POST /api/atrion/v1/documents/{id}/text`

Reads the text of a document, e.g. of a PDF, in parts of 8000 characters. document.search finds the document, also by words of its text.

| Property | Value |
|---|---|
| MCP tool | `document_text` |
| Right | atrion User |
| Type | reading |
| Operation | `document.text` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `offset` | integer |  | Where to go on: next_offset of the answer before. |
