---
description: "atrion API import_run_finish (POST /import_runs/{id}/finish): Closes the import after its last record, with the number of records it created."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_finish

`POST /api/atrion/v1/import_runs/{id}/finish`

Closes the import after its last record, with the number of records it created.

| Property | Value |
|---|---|
| MCP tool | `import_run_finish` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `import_run.finish` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `counts` | object |  | Number of records created, by kind: ``{kind: number}``. |
