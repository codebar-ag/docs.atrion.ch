---
description: "atrion API lease_guarantee_correct (POST /lease_guarantees/{id}/correct): Corrects amount, dates or note of a guarantee captured wrongly, with a required note."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_guarantee_correct

`POST /api/atrion/v1/lease_guarantees/{id}/correct`

Corrects amount, dates or note of a guarantee captured wrongly, with a required note. For another guarantor end it and create a new one.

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
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `amount` | number |  | Corrected amount in CHF; 0 when no amount is agreed. |
| `date_start` | date |  | Corrected first day. |
| `date_end` | date or null |  | Corrected last day; null opens it again. |
| `note` | string or null |  | Corrected note; null removes it. |
| `correction_note` | string | yes | Why it is corrected. |
