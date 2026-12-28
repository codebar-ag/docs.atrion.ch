---
description: "atrion API document_template_placeholders (POST /op/document_template.placeholders): Lists the placeholders a template for a kind of record may use."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_template_placeholders

`POST /api/atrion/v1/op/document_template.placeholders`

Lists the placeholders a template for a kind of record may use.

| Property | Value |
|---|---|
| MCP tool | `document_template_placeholders` |
| Right | atrion User |
| Type | reading |
| Operation | `document_template.placeholders` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `model` | string: `atrion.mandate`, `atrion.property`, `atrion.unit`, `atrion.lease`, `atrion.party` | yes | Kind of record the template is for. |
