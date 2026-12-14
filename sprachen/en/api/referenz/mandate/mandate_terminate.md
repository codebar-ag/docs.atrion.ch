---
description: "atrion API mandate_terminate (POST /mandates/{id}/terminate): Terminates an active mandate: it stays active until date_end."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_terminate

`POST /api/atrion/v1/mandates/{id}/terminate`

Terminates an active mandate: it stays active until date_end. Only atrion Administrator and the import.

| Property | Value |
|---|---|
| MCP tool | `mandate_terminate` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `mandate.terminate` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `termination_date` | date | yes | Day the termination was given. |
| `date_end` | date | yes | Last day of the management. |
| `termination_reason` | Value: id or code (`owner`, `manager`, `sale`, `dissolution`, `other`, `unknown`) | yes | Why the mandate ends: id or code; unknown for imported legacy data. |
