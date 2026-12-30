---
description: "atrion API mandate_bank_account_confirm (POST /mandate_bank_accounts/{id}/confirm): Confirms an account of a mandate as genuine, so that Odoo posts invoices …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_bank_account_confirm

`POST /api/atrion/v1/mandate_bank_accounts/{id}/confirm`

Confirms an account of a mandate as genuine, so that Odoo posts invoices with it: compare the IBAN with a document of the bank first and give the one compared. Refused when the account has another IBAN, for an account in another name and for one that is no longer in use. Needs the role atrion Administrator or the right «Validate bank account».

| Property | Value |
|---|---|
| MCP tool | `mandate_bank_account_confirm` |
| Right | account.group_validate_bank_account |
| Type | writing |
| Operation | `mandate_bank_account.confirm` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `iban` | string | yes | The IBAN compared with the document of the bank, with or without spaces. |
