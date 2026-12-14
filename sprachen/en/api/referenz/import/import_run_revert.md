---
description: "atrion API import_run_revert (POST /import_runs/{id}/revert): Deletes the records one import run created (memberships, mandates with their company, parties, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_revert

`POST /api/atrion/v1/import_runs/{id}/revert`

Deletes the records one import run created (memberships, mandates with their company, parties, settings, communications, bank accounts, addresses, contacts), in reverse load order. Records the run only changed stay. Only before go-live; only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `import_run_revert` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `import_run.revert` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
