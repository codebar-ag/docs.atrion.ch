---
description: "atrion API lease_hand_over_initial_form (POST /leases/{id}/hand_over_initial_form): Records the day the tenants received the official form, when they take …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_hand_over_initial_form

`POST /api/atrion/v1/leases/{id}/hand_over_initial_form`

Records the day the tenants received the official form, when they take over the unit at the latest. The form must be filed at the lease.

| Property | Value |
|---|---|
| MCP tool | `lease_hand_over_initial_form` |
| Right | atrion User |
| Type | writing |
| Operation | `lease.hand_over_initial_form` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `date` | date | yes | Day the tenants received the form: not in the future, and not before atrion filled it. |
