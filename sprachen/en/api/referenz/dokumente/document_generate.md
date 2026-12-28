---
description: "atrion API document_generate (POST /op/document.generate): Generates a document from a released template and files it at once as PDF/A, with its reference …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_generate

`POST /api/atrion/v1/op/document.generate`

Generates a document from a released template and files it at once as PDF/A, with its reference on the page, its type and the records it belongs to. Refused while a placeholder has no value; document_template.preview with released shows it first. It never changes afterwards.

| Property | Value |
|---|---|
| MCP tool | `document_generate` |
| Right | atrion User |
| Type | writing |
| Operation | `document.generate` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date` | date |  | Date of the document; default today. |
| `language` | string: `de`, `fr`, `it`, `en` |  | Default: the language of the party, the tenant or the mandate. |
| `mandate` | uuid |  | Mandate the document of a party belongs to and whose letterhead it gets; required for a party. Any other record has its own mandate, and another one is refused. |
| `record` | uuid | yes | Id of the record it is made for: a mandate, property, unit, lease or party, by the template. |
| `template` | uuid | yes | Released template; its document type and layout apply. |
