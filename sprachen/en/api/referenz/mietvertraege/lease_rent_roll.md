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
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error the request runs again. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `at` | date |  | Key date, also in the past or the future; default today. |
| `limit` | integer |  | Units to return; default 50. |
| `mandate` | uuid |  | Only the units of this mandate. |
| `offset` | integer |  | Units to leave out, for the next page. |
| `property` | uuid |  | Only the units of this property. |
| `state` | string: `let`, `notice`, `vacant`, `owner_occupied` |  | Only units with this status on the key date. |
| `text` | string |  | Only units whose number or tenant contains this, e.g. 12/101. |
| `unit` | uuid |  | Only this unit. |
