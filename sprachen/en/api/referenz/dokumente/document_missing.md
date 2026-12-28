---
description: "atrion API document_missing (POST /op/document.missing): Lists the documents that records should have (document_target) and lack, that ended or end soon, or …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_missing

`POST /api/atrion/v1/op/document.missing`

Lists the documents that records should have (document_target) and lack, that ended or end soon, or that were requested.

| Property | Value |
|---|---|
| MCP tool | `document_missing` |
| Right | atrion User |
| Type | reading |
| Operation | `document.missing` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `cursor` | string |  | next_cursor of the previous page, to get the next one. |
| `limit` | integer |  | Entries per page, at most 200. |
| `mandate` | uuid |  | Only this mandate, with all its records. |
| `record` | object |  | Only this record: a mandate, property or unit. |
| `record.id` | uuid | yes | Id of the record. |
| `record.type` | string: `mandate`, `property`, `building`, `unit`, `lease`, `party` | yes | Kind of record. |
| `state` | string: `missing`, `expired`, `expiring`, `requested` |  | Only this status. |
