---
description: "atrion API calculate_reference_rate (POST /op/calculate.reference_rate): Calculates how much a net rent may rise or has to fall when the mortgage reference …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# calculate_reference_rate

`POST /api/atrion/v1/op/calculate.reference_rate`

Calculates how much a net rent may rise or has to fall when the mortgage reference interest rate moved by one step of 0.25 points. For more than one step no official source gives the rates: it refuses, and you say so. It is one factor alone: others (costs, inflation, notice, form, what earlier changes left open) are not in it.

| Property | Value |
|---|---|
| MCP tool | `calculate_reference_rate` |
| Right | atrion User |
| Type | reading |
| Operation | `calculate.reference_rate` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `rate_from` | number | yes | Reference interest rate the rent is based on, in percent. |
| `rate_to` | number | yes | Reference interest rate now, in percent. |
| `rent` | number | yes | Net rent before the change in francs, without ancillary costs. |
