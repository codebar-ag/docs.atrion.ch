---
description: "atrion API document_generate_many (POST /op/document.generate_many): Generates up to 20 documents in one go, all or none, e.g. the lease of a flat and that …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_generate_many

`POST /api/atrion/v1/op/document.generate_many`

Generates up to 20 documents in one go, all or none, e.g. the lease of a flat and that of its parking space. Each record gets a document of its own, as with document.generate.

| Property | Value |
|---|---|
| MCP tool | `document_generate_many` |
| Right | atrion User |
| Type | writing |
| Operation | `document.generate_many` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `documents` | List of object | yes | The documents, each with its template and record. |
