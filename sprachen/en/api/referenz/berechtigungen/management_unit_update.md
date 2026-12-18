---
description: "atrion API management_unit_update (PATCH /management_units/{id}): Changes fields of a management unit."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# management_unit_update

`PATCH /api/atrion/v1/management_units/{id}`

Changes fields of a management unit. Fields left out stay as they are.

| Property | Value |
|---|---|
| MCP tool | `management_unit_update` |
| Right | atrion Administrator |
| Type | writing |
| Operation | `management_unit.update` version 1 |

## Parameters

| Name | In | Required | Description |
|---|---|---|---|
| `id` | path | yes | Id of the record. |
| `Idempotency-Key` | header |  | The same key with the same input within 24 hours returns the stored answer with Idempotent-Replayed: true; another input gives 409. |
| `atrion-Import-Run` | header |  | Id of a running import run (import_run.start) of this user: the write belongs to the run (audit, import_run.revert). For the atrion importer. |
| `dry_run` | query |  | Only check: run everything, save nothing, return {valid, errors} with all errors. |

## Input

| Field | Type | Required | Description |
|---|---|---|---|
| `address_contact` | Value: id or code |  | Address and sender of letters from this unit. |
| `code` | string |  | Fixed technical key; without it the unit takes the next free number (start in the settings). |
| `name` | string |  | Name |
| `sequence` | integer |  | Sequence |
| `teams` | List of Value: id or code |  | The teams that work for this management unit. |
| `users` | List of Value: id or code |  | atrion Users who see the mandates of this management unit. |
