---
description: "atrion API document_unlink (POST /documents/{id}/unlink): Removes links of a document."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_unlink

`POST /api/atrion/v1/documents/{id}/unlink`

Removes links of a document. It keeps at least one record, and one of its mandate; the document itself stays.

| Property | Value |
|---|---|
| MCP tool | `document_unlink` |
| Right | atrion User |
| Type | writing |
| Operation | `document.unlink` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `links` | List of object | yes | Records the document no longer belongs to. |
