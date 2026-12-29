---
description: "atrion API document_link (POST /documents/{id}/link): Links a document to further records of its mandate, e.g. the house rules of a property to a unit."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_link

`POST /api/atrion/v1/documents/{id}/link`

Links a document to further records of its mandate, e.g. the house rules of a property to a unit. The file is not copied; its document type must be allowed for the records.

| Property | Value |
|---|---|
| MCP tool | `document_link` |
| Right | atrion User |
| Type | writing |
| Operation | `document.link` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `links` | List of object | yes | Further records of the same mandate. |
