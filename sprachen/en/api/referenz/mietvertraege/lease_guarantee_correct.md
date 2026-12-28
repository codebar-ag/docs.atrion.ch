---
description: "atrion API lease_guarantee_correct (POST /lease_guarantees/{id}/correct): Corrects amount, dates, end reason or note of a guarantee captured wrongly, with a …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_guarantee_correct

`POST /api/atrion/v1/lease_guarantees/{id}/correct`

Corrects amount, dates, end reason or note of a guarantee captured wrongly, with a required note. For another guarantor end it and create a new one.

| Property | Value |
|---|---|
| MCP tool | `lease_guarantee_correct` |
| Right | atrion User |
| Type | writing |
| Operation | `lease_guarantee.correct` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `amount` | number |  | Corrected amount in CHF; 0 when no amount is agreed. |
| `correction_note` | string | yes | Why it is corrected. |
| `date_end` | date or null |  | Corrected last day; null opens it again. |
| `date_start` | date |  | Corrected first day. |
| `end_reason` | Value: id or code (`agreed`, `lease_ended`, `replaced`, `released`, `death`, `other`) or null |  | Corrected end reason. |
| `note` | string or null |  | Corrected note; null removes it. |
