---
description: "atrion API mandate_activate (POST /mandates/{id}/activate): Activates a mandate in draft after checking its basic data (name, address, start)."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_activate

`POST /api/atrion/v1/mandates/{id}/activate`

Activates a mandate in draft after checking its basic data (name, address, start). Returns all missing data at once. Only atrion Administrator and the import.

| Property | Value |
|---|---|
| MCP tool | `mandate_activate` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `mandate.activate` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
