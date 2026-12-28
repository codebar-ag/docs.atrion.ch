---
description: "atrion API import_run_start (POST /import_runs/start): Announces the import of this instance before its first record."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_start

`POST /api/atrion/v1/import_runs/start`

Announces the import of this instance before its first record. A second import is refused.

| Property | Value |
|---|---|
| MCP tool | `import_run_start` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `import_run.start` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `importer_version` | string |  | Version of the program that imports. |
| `source` | string: `rimo_r5`, `immotop2`, `other` | yes | Legacy system the data come from. |
