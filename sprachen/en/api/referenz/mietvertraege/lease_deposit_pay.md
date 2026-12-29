---
description: "atrion API lease_deposit_pay (POST /lease_deposits/{id}/pay): Enters that the tenant provided the deposit or a part of it: a payment, the guarantee or the …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_pay

`POST /api/atrion/v1/lease_deposits/{id}/pay`

Enters that the tenant provided the deposit or a part of it: a payment, the guarantee or the policy. The status follows: partly_paid or paid.

| Property | Value |
|---|---|
| MCP tool | `lease_deposit_pay` |
| Right | atrion User |
| Type | writing |
| Operation | `lease_deposit.pay` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `amount` | number | yes | This payment in CHF, more than 0; it adds to what was provided before. |
| `date` | date |  | Day of the payment; default today, never in the future. |
