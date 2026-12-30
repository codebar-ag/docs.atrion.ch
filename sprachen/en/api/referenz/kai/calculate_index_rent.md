---
description: "atrion API calculate_index_rent (POST /op/calculate.index_rent): Calculates an index-linked rent for a new consumer price index, which it takes from the …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# calculate_index_rent

`POST /api/atrion/v1/op/calculate.index_rent`

Calculates an index-linked rent for a new consumer price index, which it takes from the register. Only for a lease that agrees on it and binds the landlord for at least five years; what the lease says of threshold or share goes first.

| Property | Value |
|---|---|
| MCP tool | `calculate_index_rent` |
| Right | atrion User |
| Type | reading |
| Operation | `calculate.index_rent` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `base_month` | date |  | The month whose index is 100 points, as in the lease; default: a base both months are on. |
| `month_from` | date | yes | Any day of the month whose index the rent is based on. |
| `month_to` | date | yes | Any day of the month whose index counts now. |
| `rent` | number | yes | Net rent before the change in francs, without ancillary costs. |
