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
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `record` | object |  | Only this record: a mandate, property or unit. |
| `record.type` | string: `mandate`, `property`, `building`, `unit`, `lease`, `party` | yes | Kind of record. |
| `record.id` | string | yes | Id (UUID) of the record. |
| `mandate` | uuid |  | Only this mandate, with all its records. |
| `state` | string: `missing`, `expired`, `expiring`, `requested` |  | Only this status. |
| `limit` | integer |  | Entries to return; default 50. |
| `offset` | integer |  | Entries to leave out, for the next page. |
