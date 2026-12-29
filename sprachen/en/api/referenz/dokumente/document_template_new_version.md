---
description: "atrion API document_template_new_version (POST /document_templates/{id}/new_version): Starts the next version of a released template with the same text, as …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_new_version

`POST /api/atrion/v1/document_templates/{id}/new_version`

Starts the next version of a released template with the same text, as a draft; documents still come from the released one. A draft stays as it is. document_template.update does it too.

| Property | Value |
|---|---|
| MCP tool | `document_template_new_version` |
| Right | atrion User |
| Type | writing |
| Operation | `document_template.new_version` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
