---
description: "atrion API mandate_bank_account_read (GET /mandate_bank_accounts/{id}): Reads one bank account of a mandate by its id with all fields the API shows."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_bank_account_read

`GET /api/atrion/v1/mandate_bank_accounts/{id}`

Reads one bank account of a mandate by its id with all fields the API shows.

| Property | Value |
|---|---|
| MCP tool | `mandate_bank_account_read` |
| Right | atrion User |
| Type | reading |
| Operation | `mandate_bank_account.read` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
