---
description: "atrion API lease_file_initial_form (POST /leases/{id}/file_initial_form): Fills the official form for the initial rent (Art. 270 para. 2 CO) valid on the …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_file_initial_form

`POST /api/atrion/v1/leases/{id}/file_initial_form`

Fills the official form for the initial rent (Art. 270 para. 2 CO) valid on the day of signing and files it at the lease and its tenants. Refused with everything that is missing, never filled in part. It still has to be signed and handed over (lease.hand_over_initial_form).

| Property | Value |
|---|---|
| MCP tool | `lease_file_initial_form` |
| Right | atrion User |
| Type | writing |
| Operation | `lease.file_initial_form` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `language` | string: `de`, `fr` |  | Language of the form where the canton has several; default the first one. |
