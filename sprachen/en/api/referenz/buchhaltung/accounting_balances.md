---
description: "atrion API accounting_balances (POST /op/accounting.balances): The balance of every account of a mandate on a day, with debit and credit of a period; only …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# accounting_balances

`POST /api/atrion/v1/op/accounting.balances`

The balance of every account of a mandate on a day, with debit and credit of a period; only posted entries count.

| Property | Value |
|---|---|
| MCP tool | `accounting_balances` |
| Right | account.group_account_invoice |
| Type | reading |
| Operation | `accounting.balances` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date_from` | date |  | First day of the period; for income and expenses the first day of the financial year. Without it everything since the beginning. |
| `date_to` | date |  | Last day of the period; default today. |
| `mandate` | uuid |  | Mandate; without it the books of the management company. |
