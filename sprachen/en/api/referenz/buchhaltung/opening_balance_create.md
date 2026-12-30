---
description: "atrion API opening_balance_create (POST /op/opening_balance.create): Enters the opening balances of the tenants and owners of a mandate as one posted entry: …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# opening_balance_create

`POST /api/atrion/v1/op/opening_balance.create`

Enters the opening balances of the tenants and owners of a mandate as one posted entry: each on the receivables 1100 with its contact and property, credits too, against the undistributed profits. Refused while the mandate has opening balances that are not reversed. atrion does not charge rents yet.

| Property | Value |
|---|---|
| MCP tool | `opening_balance_create` |
| Right | account.group_account_user |
| Type | writing |
| Operation | `opening_balance.create` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date` | date | yes | Key date: the balances hold at the end of this day, e.g. 2026-12-31. The books must be open on it. |
| `lines` | List of object | yes | The balances, one per account. |
| `mandate` | uuid | yes | Mandate: its id. |
| `total` | number |  | Control total in CHF: the sum of the amounts of all lines. Given, it has to match or nothing is entered. |
