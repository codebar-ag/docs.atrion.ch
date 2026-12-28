---
description: "atrion API lease_preview_initial_form (POST /leases/{id}/preview_initial_form): Fills the official form for the initial rent of a lease and returns the PDF …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_preview_initial_form

`POST /api/atrion/v1/leases/{id}/preview_initial_form`

Fills the official form for the initial rent of a lease and returns the PDF or everything that is missing. Stores nothing; lease.file_initial_form files it.

| Property | Value |
|---|---|
| MCP tool | `lease_preview_initial_form` |
| Right | atrion User |
| Type | reading |
| Operation | `lease.preview_initial_form` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `language` | string: `de`, `fr` |  | Language of the form where the canton has several; default the first one. |
