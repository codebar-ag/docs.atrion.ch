---
description: "atrion API document_template_release (POST /document_templates/{id}/release): Releases the working text of a template: documents are made from it from now on."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_release

`POST /api/atrion/v1/document_templates/{id}/release`

Releases the working text of a template: documents are made from it from now on. A released version never changes; document_template.update starts the next one. Refused while the text has an unknown placeholder.

| Property | Value |
|---|---|
| MCP tool | `document_template_release` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `document_template.release` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
