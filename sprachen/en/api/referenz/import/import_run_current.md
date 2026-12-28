---
description: "atrion API import_run_current (POST /import_runs/current): Whether this instance was filled by an import already, and by which one."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_current

`POST /api/atrion/v1/import_runs/current`

Whether this instance was filled by an import already, and by which one.

| Property | Value |
|---|---|
| MCP tool | `import_run_current` |
| Right | atrion Administrator |
| Type | reading |
| Operation | `import_run.current` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. Stored are successful answers and input that breaks the schema; after any other error, for a dry run and for what only reads, the request runs again. 404 when you may not see the record of the stored answer any more. |
