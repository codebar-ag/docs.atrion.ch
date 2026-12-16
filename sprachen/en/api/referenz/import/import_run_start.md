---
description: "atrion API import_run_start (POST /op/import_run.start): Starts a run of the atrion importer and returns its id."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_start

`POST /api/atrion/v1/op/import_run.start`

Starts a run of the atrion importer and returns its id. Send it with every batch of the run: the audit notes it on every write and import_run.revert finds the records it created. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `import_run_start` |
| Right | atrion User |
| Type | writing |
| Operation | `import_run.start` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `kind` | string: `dry_run`, `import` | yes | dry_run when the batches are sent with dry_run, import when they are saved. |
| `operator` | string |  | Name of the person who runs the import in the importer. The audit and the run name them; the user of the run stays the key's technical user. |
| `source` | string: `rimo_r5`, `immotop2`, `other` | yes | Legacy system the data comes from. |
