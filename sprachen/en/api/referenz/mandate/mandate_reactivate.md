---
description: "atrion API mandate_reactivate (POST /mandates/{id}/reactivate): Takes back a termination, or brings an archived mandate back to active."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_reactivate

`POST /api/atrion/v1/mandates/{id}/reactivate`

Takes back a termination, or brings an archived mandate back to active. Only atrion Administrator.

| Property | Value |
|---|---|
| MCP tool | `mandate_reactivate` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `mandate.reactivate` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
