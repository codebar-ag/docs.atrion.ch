---
description: "atrion API lease_rent_roll (POST /op/lease.rent_roll): The rent roll on a key date: every unit with its tenant, rents, difference to the target rent and …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_rent_roll

`POST /api/atrion/v1/op/lease.rent_roll`

The rent roll on a key date: every unit with its tenant, rents, difference to the target rent and reference interest rate, or why and since when it is vacant, with the sums. Answers who lives in a unit and since when (text: 12/101), and what a property or mandate brings in.

| Property | Value |
|---|---|
| MCP tool | `lease_rent_roll` |
| Right | atrion User |
| Type | reading |
| Operation | `lease.rent_roll` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `at` | date |  | Key date, also in the past or the future; default today. |
| `cursor` | string |  | next_cursor of the previous page, to get the next one. |
| `limit` | integer |  | Entries per page, at most 200. |
| `mandate` | uuid |  | Only the units of this mandate. |
| `property` | uuid |  | Only the units of this property. |
| `state` | string: `let`, `notice`, `vacant`, `owner_occupied`, `own_use` |  | Only units with this status on the key date. |
| `text` | string |  | Only units whose number or tenant contains this, e.g. 12/101. |
| `unit` | uuid |  | Only this unit. |
