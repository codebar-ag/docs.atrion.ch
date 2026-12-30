---
description: "atrion API document_template_preview (POST /document_templates/{id}/preview): Fills the working text of a template, also a draft, or its released version …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_preview

`POST /api/atrion/v1/document_templates/{id}/preview`

Fills the working text of a template, also a draft, or its released version with a record and returns the PDF. Stores nothing; document.generate makes and files a document.

| Property | Value |
|---|---|
| MCP tool | `document_template_preview` |
| Right | atrion User |
| Type | reading |
| Operation | `document_template.preview` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date` | date |  | Date of the document, default today: it names the landlord of that day. |
| `language` | string: `de`, `fr`, `it`, `en` |  | Default: the language of the party, the tenant or the mandate. |
| `mandate` | uuid |  | Mandate whose letterhead it gets; needed only for a template for a party. |
| `record` | uuid | yes | Id of the record to fill it with: a mandate, property, unit, lease or party, by the template. |
| `released` | boolean |  | True: the released version instead of the working text. |
