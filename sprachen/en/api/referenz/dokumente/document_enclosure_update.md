---
description: "atrion API document_enclosure_update (PATCH /document_enclosures/{id}): Changes fields of an enclosure."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_enclosure_update

`PATCH /api/atrion/v1/document_enclosures/{id}`

Changes fields of an enclosure. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `document_enclosure_update` |
| Right | atrion User |
| Type | writing |
| Operation | `document_enclosure.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `content` | string |  | The PDF in base64, without password protection. The management has the right to use it; atrion delivers no texts of others. |
| `edition` | string |  | Edition as the document names it, e.g. 2026. |
| `language` | string: `de`, `fr`, `it`, `en` |  | Only for texts in this language; null: for all. |
| `name` | string |  | Title as the document names it, e.g. Allgemeine Bedingungen. |
