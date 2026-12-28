---
description: "atrion API accounting_open_items (POST /op/accounting.open_items): What is open today, by partner: receivables or payables of a mandate."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# accounting_open_items

`POST /api/atrion/v1/op/accounting.open_items`

What is open today, by partner: receivables or payables of a mandate. The single items are in journal_item.search (reconciled false) and the invoices in journal_entry.search (payment_state).

| Property | Value |
|---|---|
| MCP tool | `accounting_open_items` |
| Right | account.group_account_invoice |
| Type | reading |
| Operation | `accounting.open_items` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `mandate` | uuid |  | Mandate; without it the books of the management company. |
| `overdue` | boolean |  | True: only what was due before today. |
| `side` | string: `receivable`, `payable` | yes | receivable: what others owe, e.g. tenants and owners; payable: what is owed to suppliers. |
