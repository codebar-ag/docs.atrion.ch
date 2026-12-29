---
description: "atrion API ownership_correct (POST /ownerships/{id}/correct): Corrects share, dates, lessor or end reason of an ownership captured wrongly, with a required …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# ownership_correct

`POST /api/atrion/v1/ownerships/{id}/correct`

Corrects share, dates, lessor or end reason of an ownership captured wrongly, with a required note. The rules of every day still hold.

| Property | Value |
|---|---|
| MCP tool | `ownership_correct` |
| Right | atrion User |
| Type | writing |
| Operation | `ownership.correct` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `correction_note` | string | yes | Why it is corrected. |
| `date_end` | date or null |  | Corrected end; null makes it current again. |
| `date_start` | date |  | Corrected start. |
| `end_reason` | Value: id or code (`sale`, `death`, `divorce`, `left`, `other`) or null |  | Corrected end reason. |
| `is_lessor` | boolean |  | Corrected lessor. |
| `share` | object |  | Corrected share as a fraction. |
| `share.denominator` | integer | yes | Lower number, e.g. 3. |
| `share.numerator` | integer | yes | Upper number, e.g. 1. |
