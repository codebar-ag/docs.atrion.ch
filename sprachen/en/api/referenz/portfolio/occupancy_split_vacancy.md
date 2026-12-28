---
description: "atrion API occupancy_split_vacancy (POST /units/{id}/split_vacancy): Changes the vacancy of a unit from a day: the vacancy of that day ends the day before …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# occupancy_split_vacancy

`POST /api/atrion/v1/units/{id}/split_vacancy`

Changes the vacancy of a unit from a day: the vacancy of that day ends the day before and a new one with the new reason starts. Only vacancies; «let» comes from a lease, never by hand.

| Property | Value |
|---|---|
| MCP tool | `occupancy_split_vacancy` |
| Right | atrion User |
| Type | writing |
| Operation | `occupancy.split_vacancy` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `available_from` | date |  | From when the unit can be let. |
| `date_start` | date | yes | First day of the new vacancy; may lie in the future. |
| `note` | string |  | Note on the new vacancy. |
| `planned_end` | date |  | The new vacancy is planned until then, e.g. renovation until 30 June. |
| `vacancy_reason` | Value: id or code (`first_letting`, `renovation`, `vacant`, `not_lettable`, `own_use`) | yes | Reason of the new vacancy: id or code, e.g. renovation. |
