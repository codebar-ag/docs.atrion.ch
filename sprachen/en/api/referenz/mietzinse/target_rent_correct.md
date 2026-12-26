---
description: "atrion API target_rent_correct (POST /target_rents/{id}/correct): Corrects the dates or amounts of a target rent captured wrongly, with a required note."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_correct

`POST /api/atrion/v1/target_rents/{id}/correct`

Corrects the dates or amounts of a target rent captured wrongly, with a required note. For a new rent from a day use target_rent.create.

| Property | Value |
|---|---|
| MCP tool | `target_rent_correct` |
| Right | atrion User |
| Type | writing |
| Operation | `target_rent.correct` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date_start` | date |  | Corrected first day. |
| `date_end` | date or null |  | Corrected last day; null opens it again. |
| `components` | List of object |  | The complete list of components, each one once. |
| `note` | string or null |  | Corrected note; null removes it. |
| `correction_note` | string | yes | Why it is corrected. |
