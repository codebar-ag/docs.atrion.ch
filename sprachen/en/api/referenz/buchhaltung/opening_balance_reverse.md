---
description: "atrion API opening_balance_reverse (POST /journal_entries/{id}/reverse): Reverses the opening balances of a mandate, the only way to correct them, and …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# opening_balance_reverse

`POST /api/atrion/v1/journal_entries/{id}/reverse`

Reverses the opening balances of a mandate, the only way to correct them, and returns the reversal; both entries stay. What was paid on them is open again. Then the right ones can be entered.

| Property | Value |
|---|---|
| MCP tool | `opening_balance_reverse` |
| Right | account.group_account_user |
| Type | writing |
| Operation | `opening_balance.reverse` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date` | date |  | Day of the reversal; default the day of the entry, never before it. |
| `reason` | string | yes | Why the balances were wrong. |
