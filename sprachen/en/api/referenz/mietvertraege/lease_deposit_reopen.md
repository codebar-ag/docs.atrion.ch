---
description: "atrion API lease_deposit_reopen (POST /lease_deposits/{id}/reopen): Takes back the release of a deposit that was entered by mistake, with a reason."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_deposit_reopen

`POST /api/atrion/v1/lease_deposits/{id}/reopen`

Takes back the release of a deposit that was entered by mistake, with a reason.

| Property | Value |
|---|---|
| MCP tool | `lease_deposit_reopen` |
| Right | atrion User |
| Type | writing |
| Operation | `lease_deposit.reopen` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `reason` | string | yes | Why the release is taken back. |
