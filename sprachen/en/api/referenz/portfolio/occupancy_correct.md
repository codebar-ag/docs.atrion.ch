---
description: "atrion API occupancy_correct (POST /occupancies/{id}/correct): Corrects reason, start, planned end or available from of a vacancy captured wrongly, with a …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# occupancy_correct

`POST /api/atrion/v1/occupancies/{id}/correct`

Corrects reason, start, planned end or available from of a vacancy captured wrongly, with a required note for its history. The occupancies stay without gaps.

| Property | Value |
|---|---|
| MCP tool | `occupancy_correct` |
| Right | atrion User |
| Type | writing |
| Operation | `occupancy.correct` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `available_from` | date or null |  | Corrected available from; null removes it. |
| `correction_note` | string | yes | Why the occupancy is corrected. |
| `date_start` | date |  | Corrected first day; the previous occupancy ends the day before. |
| `planned_end` | date or null |  | Corrected planned end; null removes it. |
| `vacancy_reason` | Value: id or code (`first_letting`, `renovation`, `vacant`, `not_lettable`, `own_use`) |  | Corrected reason: id or code. |
