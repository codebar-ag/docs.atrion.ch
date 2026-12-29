---
description: "atrion API lease_deposit_release (POST /lease_deposits/{id}/release): Releases a deposit."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_release

`POST /api/atrion/v1/lease_deposits/{id}/release`

Releases a deposit. The shares of tenant and landlord add up to exactly what was provided; nothing is booked.

| Property | Value |
|---|---|
| MCP tool | `lease_deposit_release` |
| Right | atrion User |
| Type | writing |
| Operation | `lease_deposit.release` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `amount_landlord` | number | yes | What the landlord keeps, in CHF. |
| `amount_tenant` | number | yes | What the tenant gets back, in CHF. |
| `date` | date |  | Day of the release; default today, never in the future. |
