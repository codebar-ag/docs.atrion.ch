---
description: "atrion API unit_ownership_correct (POST /unit_ownerships/{id}/correct): Corrects share, dates, end reason or whether the owner lives there, of the ownership …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_ownership_correct

`POST /api/atrion/v1/unit_ownerships/{id}/correct`

Corrects share, dates, end reason or whether the owner lives there, of the ownership of a unit captured wrongly, with a required note. The rules of every day still hold.

| Property | Value |
|---|---|
| MCP tool | `unit_ownership_correct` |
| Right | atrion User |
| Type | writing |
| Operation | `unit_ownership.correct` version 1 |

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
| `owner_occupied` | boolean |  | Corrected: whether the owner lives in the unit. |
| `share` | object |  | Corrected share as a fraction. |
| `share.denominator` | integer | yes | Lower number, e.g. 3. |
| `share.numerator` | integer | yes | Upper number, e.g. 1. |
