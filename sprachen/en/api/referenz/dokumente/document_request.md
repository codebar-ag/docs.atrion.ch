---
description: "atrion API document_request (POST /op/document.request): Asks a contact by e-mail for a missing document."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_request

`POST /api/atrion/v1/op/document.request`

Asks a contact by e-mail for a missing document. The contact uploads it over a link; it is then filed at the record with its type. atrion reminds once before the deadline.

| Property | Value |
|---|---|
| MCP tool | `document_request` |
| Right | atrion User |
| Type | writing |
| Operation | `document.request` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `contact` | uuid | yes | Contact who is asked, by e-mail. |
| `days` | integer |  | Days until the deadline; default 14. |
| `message` | string |  | A note in the e-mail; simple HTML is kept. |
| `name` | string |  | How the e-mail names the document; default: its type and the record. |
| `record` | object | yes | The mandate, property or unit that lacks the document. |
| `record.id` | uuid | yes | Id of the record. |
| `record.type` | string: `mandate`, `property`, `building`, `unit`, `lease`, `party` | yes | Kind of record. |
| `type` | Value: id or code | yes | Document type, one of document.missing. |
