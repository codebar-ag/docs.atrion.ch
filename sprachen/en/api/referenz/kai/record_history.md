---
description: "atrion API record_history (POST /op/record.history): What changed on a record and when: every field with its value before and after, and events such as an …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# record_history

`POST /api/atrion/v1/op/record.history`

What changed on a record and when: every field with its value before and after, and events such as an activation. Only fields the person may read, and never who changed them. For what holds today read the record itself.

| Property | Value |
|---|---|
| MCP tool | `record_history` |
| Right | atrion User |
| Type | reading |
| Operation | `record.history` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | uuid | yes | Id of the record. |
| `limit` | integer |  | Entries at most, the newest first. |
| `resource` | string: `mandate`, `property`, `building`, `unit`, `lease`, `contact`, `party` | yes | What the record is. |
