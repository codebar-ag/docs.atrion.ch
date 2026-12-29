---
description: "atrion API lease_form_duty_check (POST /op/lease_form_duty.check): Says whether a lease of this unit signed on a day needs the official form for the initial …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_form_duty_check

`POST /api/atrion/v1/op/lease_form_duty.check`

Says whether a lease of this unit signed on a day needs the official form for the initial rent (Art. 270 para. 2 CO), and which form is the valid one. Changes nothing.

| Property | Value |
|---|---|
| MCP tool | `lease_form_duty_check` |
| Right | atrion User |
| Type | reading |
| Operation | `lease_form_duty.check` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date_signed` | date |  | Day the lease is signed; default today. It decides, not the start. |
| `unit` | uuid | yes | Unit: its id. |
