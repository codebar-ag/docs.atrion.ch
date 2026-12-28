---
description: "atrion API payment_read (GET /payments/{id}): Reads one payment by its id with all fields the API shows."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# payment_read

`GET /api/atrion/v1/payments/{id}`

Reads one payment by its id with all fields the API shows.

| Property | Value |
|---|---|
| MCP tool | `payment_read` |
| Right | account.group_account_invoice |
| Type | reading |
| Operation | `payment.read` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
